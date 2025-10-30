import React from "react";

export default function CategoryFilter({
  categorias,
  categoriaSelecionada,
  setCategoriaSelecionada,
}) {
  return (
    <div className="flex flex-wrap gap-3 justify-center">
      <button
        onClick={() => setCategoriaSelecionada(null)}
        className={`px-4 py-2 rounded-lg text-sm font-semibold transition ${
          categoriaSelecionada === null
            ? "bg-green-600 text-white"
            : "bg-gray-200 hover:bg-gray-300"
        }`}
      >
        Todas
      </button>

      {categorias.map((cat) => (
        <button
          key={cat.id}
          onClick={() => setCategoriaSelecionada(cat.id)}
          className={`px-4 py-2 rounded-lg text-sm font-semibold transition ${
            categoriaSelecionada === cat.id
              ? "bg-green-600 text-white"
              : "bg-gray-200 hover:bg-gray-300"
          }`}
        >
          {cat.nome}
        </button>
      ))}
    </div>
  );
}
