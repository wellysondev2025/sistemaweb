import React from "react";

export default function Cardapio({ produtos, adicionarAoCarrinho }) {
  return (
    <table className="w-full border-collapse">
      <thead>
        <tr className="text-left border-b border-gray-300">
          <th className="py-2">Foto</th>
          <th className="py-2">Nome</th>
          <th className="py-2">Descrição</th>
          <th className="py-2">Preço</th>
          <th className="py-2">Adicionar</th>
        </tr>
      </thead>
      <tbody>
        {produtos.map((produto) => (
          <tr
            key={produto.id}
            className="border-b border-gray-200 hover:bg-gray-50 transition"
          >
            <td className="py-2">
              <img
                src={produto.imagem_url || "https://via.placeholder.com/50"}
                alt={produto.nome}
                className="w-12 h-12 object-cover rounded"
              />
            </td>
            <td className="py-2 font-medium text-gray-800">{produto.nome}</td>
            <td className="py-2 text-gray-600 text-sm">
              {produto.descricao || "-"}
            </td>
            <td className="py-2 text-gray-800">R$ {produto.preco}</td>
            <td className="py-2">
              <button
                onClick={() => adicionarAoCarrinho(produto)}
                className="bg-[#b33a3a] hover:bg-[#992b2b] text-white px-3 py-1 rounded font-medium transition"
              >
                Adicionar ao carrinho
              </button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
