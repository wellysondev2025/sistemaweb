import React from "react";

export default function Navbar({ carrinho, setCarrinho }) {
  return (
    <nav className="bg-[#b33a3a] text-white flex justify-between items-center px-6 py-3 shadow-md">
      <div className="font-bold text-lg">🍕 Pizzaria Digital</div>
      <ul className="flex gap-6">
        <li className="hover:underline cursor-pointer">Cardápio</li>
        <li className="hover:underline cursor-pointer">Sobre</li>
        <li className="hover:underline cursor-pointer">Contato</li>
      </ul>
    </nav>
  );
}