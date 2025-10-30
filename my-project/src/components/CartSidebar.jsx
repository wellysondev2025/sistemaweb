import React from "react";

export default function CartSidebar({ carrinho, setCarrinho }) {
  const aumentarQuantidade = (id) => {
    setCarrinho(prev =>
      prev.map(item =>
        item.id === id ? { ...item, quantidade: item.quantidade + 1 } : item
      )
    );
  };

  const diminuirQuantidade = (id) => {
    setCarrinho(prev =>
      prev.map(item =>
        item.id === id
          ? { ...item, quantidade: Math.max(item.quantidade - 1, 1) }
          : item
      )
    );
  };

  const removerDoCarrinho = (id) => {
    setCarrinho(prev => prev.filter(item => item.id !== id));
  };

  const total = carrinho.reduce(
    (acc, item) => acc + item.preco * item.quantidade,
    0
  );

  return (
    <div className="bg-[#fff5f0] rounded-lg p-4 flex flex-col h-full shadow-sm">
      <h2 className="text-lg font-semibold text-gray-800 mb-4 border-b border-gray-300 pb-2">
        🧾 Seu Recibo
      </h2>

      {carrinho.length === 0 ? (
        <p className="text-gray-500 text-sm">Nenhum item adicionado ainda.</p>
      ) : (
        <div className="flex-1 overflow-y-auto space-y-3">
          {carrinho.map(item => (
            <div key={item.id} className="flex justify-between items-start">
              <div className="flex-1">
                <p className="font-medium text-gray-800">{item.nome}</p>
                <p className="text-gray-600 text-sm">
                  R$ {item.preco} x {item.quantidade} ={" "}
                  <span className="font-semibold text-gray-800">
                    R$ {(item.preco * item.quantidade).toFixed(2)}
                  </span>
                </p>
                <div className="flex gap-2 mt-1">
                  <button
                    onClick={() => diminuirQuantidade(item.id)}
                    className="px-2 py-0.5 bg-[#b33a3a] text-white rounded hover:bg-[#992b2b] transition text-sm"
                  >
                    -
                  </button>
                  <span className="px-2 py-0.5 text-gray-800 text-sm">{item.quantidade}</span>
                  <button
                    onClick={() => aumentarQuantidade(item.id)}
                    className="px-2 py-0.5 bg-[#b33a3a] text-white rounded hover:bg-[#992b2b] transition text-sm"
                  >
                    +
                  </button>
                </div>
              </div>
              <button
                onClick={() => removerDoCarrinho(item.id)}
                className="text-red-500 hover:text-red-700 font-bold text-sm ml-2"
              >
                x
              </button>
            </div>
          ))}
        </div>
      )}

      {carrinho.length > 0 && (
        <div className="mt-4 border-t border-gray-300 pt-3">
          <p className="font-semibold text-right text-gray-800 text-lg">
            Total: R$ {total.toFixed(2)}
          </p>
        </div>
      )}
    </div>
  );
}
