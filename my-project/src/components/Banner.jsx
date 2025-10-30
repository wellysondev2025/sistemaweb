import React from "react";

export default function Banner() {
  return (
    <div
      className="w-full h-64 bg-cover bg-center flex items-center justify-center"
      style={{ backgroundImage: "url('https://images.unsplash.com/photo-1601924582971-7c9c3b17f531?auto=format&fit=crop&w=1470&q=80')" }}
    >
      <h1 className="text-white text-4xl font-bold bg-red-700/60 px-4 py-2 rounded">
        Pizzaria Digital
      </h1>
    </div>
  );
}
