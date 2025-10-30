import React, { useEffect, useState } from "react";
import Navbar from "./components/Navbar";
import Cardapio from "./components/Cardapio";
import CartSidebar from "./components/CartSidebar";
import CategoryFilter from "./components/CategoryFilter";

export default function App() {
  const [produtos, setProdutos] = useState([]);
  const [categorias, setCategorias] = useState([]);
  const [categoriaSelecionada, setCategoriaSelecionada] = useState(null);
  const [carrinho, setCarrinho] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/produtos/")
      .then((res) => res.json())
      .then(setProdutos)
      .catch((err) => console.error("Erro ao buscar produtos:", err));

    fetch("http://127.0.0.1:8000/api/categorias/")
      .then((res) => res.json())
      .then(setCategorias)
      .catch((err) => console.error("Erro ao buscar categorias:", err));
  }, []);

  const adicionarAoCarrinho = (produto) => {
    setCarrinho((prev) => {
      const existe = prev.find((item) => item.id === produto.id);
      if (existe) {
        return prev.map((item) =>
          item.id === produto.id
            ? { ...item, quantidade: item.quantidade + 1 }
            : item
        );
      }
      return [...prev, { ...produto, quantidade: 1 }];
    });
  };

  return (
    <div className="min-h-screen bg-[#fff5f0]">
      {/* Banner */}
      <div
        className="w-full h-60 bg-cover bg-center flex items-center justify-center"
        style={{
          backgroundImage:
            'url("https://images.unsplash.com/photo-1601924638867-3ec14e91eaa7?auto=format&fit=crop&w=1350&q=80")',
        }}
      >
        <h1 className="text-4xl font-bold text-white drop-shadow-lg">
          Pizzaria Digital
        </h1>
      </div>

      {/* Navbar */}
      <Navbar />

      {/* Filtro de categorias */}
      <div className="max-w-7xl mx-auto p-6">
        <CategoryFilter
          categorias={categorias}
          categoriaSelecionada={categoriaSelecionada}
          setCategoriaSelecionada={setCategoriaSelecionada}
        />
      </div>

      {/* Conteúdo principal: cardápio + carrinho na sidebar */}
      <main className="max-w-7xl mx-auto p-6 flex gap-8">
        {/* Cardápio à esquerda */}
        <div className="flex-1">
          <Cardapio
            produtos={categoriaSelecionada ? produtos.filter(p => p.categoria === categoriaSelecionada) : produtos}
            adicionarAoCarrinho={adicionarAoCarrinho}
          />
        </div>

        {/* Sidebar do carrinho à direita */}
        <div className="w-80">
          <CartSidebar carrinho={carrinho} setCarrinho={setCarrinho} />
        </div>
      </main>
    </div>
  );
}
