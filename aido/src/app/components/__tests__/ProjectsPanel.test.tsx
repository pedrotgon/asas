import React from "react";
import { render, screen } from "@testing-library/react";

import ProjectsPanel, { type Area, type Project } from "../ProjectsPanel";

describe("<ProjectsPanel />", () => {
  const baseProjects: Project[] = [
    { id: 1, name: "Projeto A", description: "Primeiro projeto", created_at: new Date().toISOString() },
    { id: 2, name: "Projeto B", description: "Segundo projeto", created_at: new Date().toISOString() },
  ];

  const areas: Area[] = [
    { id: 1, name: "Operacoes", slug: "operacoes" },
    { id: 2, name: "Financeiro", slug: "financeiro" },
  ];

  it("exibe os nomes dos projetos e destaca o selecionado", () => {
    render(
      <ProjectsPanel
        projects={baseProjects}
        areas={areas}
        selectedAreaId="all"
        onChangeArea={() => {}}
        activeProjectId={2}
        onSelectProject={() => {}}
        onCreateProject={async () => {}}
        isLoading={false}
      />,
    );

    expect(screen.getByLabelText("Filtrar por area")).toBeInTheDocument();
    expect(screen.getByText("Projeto A")).toBeInTheDocument();
    const active = screen.getByText("Projeto B");
    expect(active).toBeInTheDocument();
    expect(active.closest("button")).toHaveClass("border-indigo-500");
  });
});
