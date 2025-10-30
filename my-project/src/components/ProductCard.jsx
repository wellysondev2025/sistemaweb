import React from "react";

export default function ProductCard({ produto, adicionarAoCarrinho }) {
  return (
    <div className="bg-white rounded-lg overflow-hidden border border-gray-200 hover:shadow-md transition">
      <img
        src={produto.imagem_url || "https://via.placeholder.com/300x200"}
        alt={produto.nome}
        className="w-full h-36 object-cover"
      />
      <div className="p-4 flex flex-col gap-1">
        <h2 className="text-lg font-medium text-gray-800">{produto.nome}</h2>
        <p className="text-gray-600 text-sm">R$ {produto.preco}</p>
        <button
          onClick={() => adicionarAoCarrinho(produto)}
          className="mt-2 bg-green-600 hover:bg-green-700 text-white text-sm font-medium py-1.5 rounded transition"
        >
          Adicionar
        </button>
      </div>
    </div>
  );
}
