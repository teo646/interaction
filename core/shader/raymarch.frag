#version 330 core
out vec4 FragColor;

in vec2 TexCoords;

uniform sampler3D volumeTex;  // 연기용 3D Noise Texture
uniform mat4 invProjection;
uniform mat4 invView;
uniform vec3 camPos;
uniform vec3 lightDir;
uniform float uTime;

const int MAX_STEPS = 128;
const float STEP_SIZE = 0.02;

void main()
{
    // --- Ray setup ---
    vec2 ndc = TexCoords * 2.0 - 1.0;
    vec4 clipPos = vec4(ndc, 0.0, 1.0);
    vec4 eyePos = invProjection * clipPos;
    eyePos /= eyePos.w;

    vec3 rayDir = normalize((invView * vec4(eyePos.xyz, 0.0)).xyz);
    vec3 origin = camPos;

    vec3 accumColor = vec3(0.0);
    float accumAlpha = 0.0;

    float t = 0.0;

    for (int i = 0; i < MAX_STEPS; i++)
    {
        vec3 pos = origin + rayDir * t;

        // --- Bounding box check ([-0.5, 0.5]) ---
        //if (abs(pos.x) > 0.5 || abs(pos.y) > 0.5 || abs(pos.z) > 0.5)
        //    break;

        // --- Texture sampling ---
        vec3 texCoord = pos + vec3(0.5); // 0~1 range
        texCoord.y += uTime * 0.02;      // Smoke rising
        texCoord.x += sin(uTime * 0.3) * 0.05; // Wind effect
        texCoord.z += cos(uTime * 0.2) * 0.05;

        float density = texture(volumeTex, texCoord).r;
        density = pow(density, 1.5); // Softer edges

        // Turbulence (detail noise)
        density += 0.25 * texture(volumeTex, texCoord * 2.0).r;
        density = clamp(density, 0.0, 1.0);

        // --- Lighting ---
        float lighting = max(dot(normalize(lightDir), rayDir), 0.0);
        vec3 smokeColor = vec3(0.9, 0.85, 0.8) * (0.6 + lighting * 0.4);

        // --- Opacity (Beer-Lambert) ---
        float opacity = density * 0.1;
        opacity = 1.0 - exp(-opacity * 4.0);

        // --- Alpha blending ---
        float alphaStep = opacity * (1.0 - accumAlpha);
        accumColor += smokeColor * alphaStep;
        accumAlpha += alphaStep;

        if (accumAlpha > 0.95)
            break;

        t += STEP_SIZE;
    }

    FragColor = vec4(accumColor, accumAlpha);
}

