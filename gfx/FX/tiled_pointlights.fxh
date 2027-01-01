PixelShader =
{
 ConstantBuffer( 2, 62 )
 {
  float4 GridStart_InvCellSize;
 }
 Code
 [[
 float MfuReach(float4 place, float4 tone)
 {
  // Marker height stores the province's formation scale.
  bool beacon = abs(tone.w - 13.0) < 0.02 &&
   (abs(place.w - 16.25) < 0.02 || abs(place.w - 24.25) < 0.02 ||
    abs(place.w - 32.25) < 0.02 || abs(place.w - 40.25) < 0.02);
  return beacon ? 17.0 * max(0.10, (place.y-9.5) * 0.125) : 0.0;
 }
 #if defined(RIM_LIGHT) && defined(ATLAS) && !defined(PDX_SNOW)
 // In a saturated cell, nearby gun flashes can displace the marker.
 // Inspect a neighbouring cell but still measure from the same hull.
 bool MfuAdjacentMask(float2 anchor, float2 uv, in sampler2D samples, in sampler2D tiles)
 {
  float4 ids = 255.0 * tex2Dlod(tiles, float4(uv,0,0));
  for (int n = 0; n < 4; n++) {
   if (ids[n] > 254.5) break;
   float u = (ids[n] + 0.25) / 64.0;
   float4 place = tex2Dlod(samples, float4(u,0,0,0));
   float4 tone = tex2Dlod(samples, float4(u + 0.0078125,0,0,0));
   if (distance(anchor, place.xz) < MfuReach(place,tone)) return true;
  }
  return false;
 }
 #endif
 bool MfuLighting(float3 anchor, LightingProperties surface, in sampler2D samples, in sampler2D tiles, inout float3 diffuseSum, inout float3 specSum)
 {
  bool marked = false;
  float2 loc = surface._WorldSpacePos.xz;
  // The light grid only holds four entries per cell. Look up the entire
  // idle hull at its origin, so a cell boundary cannot cut it in half.
  float2 lookup = loc;
  #if defined(RIM_LIGHT) && defined(ATLAS) && !defined(PDX_SNOW)
   bool atSea = abs(anchor.y-9.5) < 0.06;
   if (atSea) lookup = anchor.xz;
  #endif
  float2 cell = (lookup - GridStart_InvCellSize.xy) * (GridStart_InvCellSize.zw / 64.0);
  float4 indices = 255.0 * tex2Dlod(tiles, float4(cell,0,0));
  float3 localDiffuse = float3(0,0,0);
  float3 localSpec = float3(0,0,0);
  for (int slot = 0; slot < 4; slot++) {
   float index = indices[slot];
   if (index > 254.5) break;
   float u = (index + 0.25) / 64.0;
   float4 place = tex2Dlod(samples, float4(u,0,0,0));
   float4 tone = tex2Dlod(samples, float4(u + 0.0078125,0,0,0));
   PointLight lamp = GetPointLight(place,tone);
   float reach = MfuReach(place,tone);
   if (reach > 0) {
    #if defined(RIM_LIGHT) && defined(ATLAS) && !defined(PDX_SNOW)
     float offset = distance(anchor.xz,place.xz);
     if (atSea && offset < reach) clip(-1.0);
    #else
     if (distance(loc,place.xz) < reach + 3.0) marked = true;
    #endif
   } else {
    CalculatePointLight(lamp,surface,localDiffuse,localSpec);
   }
  }
  #if defined(RIM_LIGHT) && defined(ATLAS) && !defined(PDX_SNOW)
   if (atSea && indices.w < 254.5) {
    float2 stepUV = GridStart_InvCellSize.zw * (10.0/64.0);
    if (MfuAdjacentMask(anchor.xz,cell-float2(stepUV.x,0),samples,tiles) ||
        MfuAdjacentMask(anchor.xz,cell+float2(stepUV.x,0),samples,tiles) ||
        MfuAdjacentMask(anchor.xz,cell-float2(0,stepUV.y),samples,tiles) ||
        MfuAdjacentMask(anchor.xz,cell+float2(0,stepUV.y),samples,tiles)) clip(-1.0);
   }
  #endif
  diffuseSum += localDiffuse;
  specSum += localSpec;
  return marked;
 }
 // The seabed sees the per-tile lights. Relay one coverage value via the
 // refraction buffer so the water can drop the hidden ship's shadow.
 bool MfuFloor(float3 xyz, float3 nrm, float3 albedo, float3 ocean, in sampler2D maps, in sampler2D grid, out float4 result) {
  LightingProperties floorSample;
  floorSample._WorldSpacePos = xyz;
  floorSample._Normal = nrm;
  floorSample._Diffuse = albedo;
  floorSample._Glossiness = MAP_SPECULAR_WIDTH;
  floorSample._ToCameraDir = normalize(vCamPos - xyz);
  floorSample._SpecularColor = 0.1 * SunDiffuseIntensity.rgb;
  floorSample._NonLinearGlossiness = GetNonLinearGlossiness(MAP_SPECULAR_WIDTH);
  float3 direct, shine;
  CalculateSunLight(floorSample,1.0,direct,shine);
  bool found = MfuLighting(float3(0,0,0),floorSample,maps,grid,direct,shine);
  float level = saturate((xyz.y - 5.3) / 7.7);
  result = float4(lerp(ocean,ComposeLight(floorSample,direct,shine),level),0.411765);
  return found;
 }
 #define WATER_COLOR_LIGHTNESS 0.5; float4 mfuFloorColor; if (MfuFloor(Input.prepos,normal,diffuse,waterColorTint,LightDataMap,LightIndexMap,mfuFloorColor)) return mfuFloorColor
 #if !defined(NO_REFRACTIONS) && !defined(LOW_END_GFX)
  #define SHADOW_WEIGHT_WATER (abs(tex2Dlod(WaterRefraction,float4(refractiveUV,0,0)).a - 0.411765) < 0.015 ? 0.0 : 0.5)
 #endif
 #if defined(RIM_LIGHT) && defined(ATLAS) && !defined(PDX_SNOW)
  #define CalculatePointLights(p,s,i,d,l) MfuLighting(mul(WorldMatrix,float4(0,0,0,1)).xyz / WorldMatrix[3][3],p,s,i,d,l)
 #else
  #define CalculatePointLights(p,s,i,d,l) MfuLighting(float3(0,0,0),p,s,i,d,l)
 #endif
 // Standard skinned meshes have fixed UVs. Ship normals are packed in
 // green and alpha, unlike the RGB normals of ordinary standard meshes.
 #if !defined(PDX_IMPROVED_BLINN_PHONG) && !defined(PDX_SNOW)
  float3 MfuMeshNormal(in sampler2D mapSampler, float2 uv) {
   // The five ship maps duplicate red in green, with blue at 0 or
   // 1/31 after compression. A forward RGB normal has blue >= 0.5.
   float4 packedNormal = tex2D(mapSampler, uv);
   if (packedNormal.b < 0.04 && abs(packedNormal.r - packedNormal.g) < 0.08 &&
       packedNormal.a > 0.001 && packedNormal.a < 0.999)
    return UnpackRRxGNormal(packedNormal);
   return UnpackNormal(mapSampler, uv);
  }
  #define UnpackNormal(tex,uv) MfuMeshNormal(tex,uv)
 #endif
 ]]
}
