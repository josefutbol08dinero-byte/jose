import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";

// Escena de prueba: un cubo y una esfera girando con luces básicas.
const Cube: React.FC<{ frame: number }> = ({ frame }) => {
  const rotation = frame * 0.03;
  return (
    <mesh rotation={[rotation, rotation * 1.3, 0]} position={[-1.4, 0, 0]}>
      <boxGeometry args={[1.6, 1.6, 1.6]} />
      <meshStandardMaterial color="#ff6b35" roughness={0.4} metalness={0.2} />
    </mesh>
  );
};

const Sphere: React.FC<{ frame: number }> = ({ frame }) => {
  const bob = Math.sin(frame * 0.1) * 0.6;
  return (
    <mesh position={[1.4, bob, 0]}>
      <sphereGeometry args={[0.9, 48, 48]} />
      <meshStandardMaterial color="#4ecdc4" roughness={0.2} metalness={0.5} />
    </mesh>
  );
};

export const Scene3DTest: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames, width, height } = useVideoConfig();

  const fade = interpolate(frame, [0, 20, durationInFrames - 20, durationInFrames], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ backgroundColor: "#111" }}>
      <ThreeCanvas width={width} height={height} style={{ opacity: fade }}>
        <ambientLight intensity={0.4} />
        <directionalLight position={[3, 5, 4]} intensity={1.2} />
        <Cube frame={frame} />
        <Sphere frame={frame} />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
