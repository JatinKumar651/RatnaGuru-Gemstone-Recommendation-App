import React, { useRef } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Environment, Float, MeshRefractionMaterial } from '@react-three/drei';

const GemGeometry = () => {
  const meshRef = useRef();

  useFrame((state, delta) => {
    meshRef.current.rotation.y += delta * 0.2;
    meshRef.current.rotation.z += delta * 0.1;
  });

  return (
    <Float speed={2} rotationIntensity={0.5} floatIntensity={1}>
      <mesh ref={meshRef}>
        <octahedronGeometry args={[1.5, 0]} />
        <meshPhysicalMaterial 
          color="#d97706" 
          transmission={0.9} 
          opacity={1} 
          metalness={0} 
          roughness={0} 
          ior={1.5} 
          thickness={1} 
          specularIntensity={1} 
          clearcoat={1} 
        />
      </mesh>
    </Float>
  );
};

const Gemstone3D = () => {
  return (
    <div className="w-full h-64 md:h-96 rounded-xl overflow-hidden bg-slate-50 border border-gray-100 flex items-center justify-center relative">
      <div className="absolute inset-0 opacity-10 pointer-events-none mix-blend-multiply bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-slate-200 to-transparent"></div>
      <Canvas camera={{ position: [0, 0, 5], fov: 45 }}>
        <ambientLight intensity={0.5} />
        <directionalLight position={[10, 10, 5]} intensity={1} />
        <directionalLight position={[-10, -10, -5]} intensity={0.5} color="#d97706" />
        <GemGeometry />
        <OrbitControls enableZoom={false} autoRotate autoRotateSpeed={1} />
        <Environment preset="city" />
      </Canvas>
    </div>
  );
};

export default Gemstone3D;
