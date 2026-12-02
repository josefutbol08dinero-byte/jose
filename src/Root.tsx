import React from "react";
import { Composition } from "remotion";
import { Scene3DTest } from "./Scene3DTest";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Test3D"
      component={Scene3DTest}
      durationInFrames={150}
      fps={30}
      width={1280}
      height={720}
    />
  );
};
