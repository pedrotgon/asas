"use client";

import { type ChangeEvent, useState } from "react";

export type Project = {
  id: number;
  name: string;
  description?: string | null;
  created_at: string;
};

export type Area = {
  id: number;
  name: string;
  slug: string;
};

type ProjectsPanelProps = {
  projects: Project[];
  areas: Area[];
  selectedAreaId: number | "all";
  onChangeArea: (areaId: number | "all") => void;
  activeProjectId: number | null;
  onSelectProject: (projectId: number) => void;
  onCreateProject: (name: string) => Promise<void>;
  isLoading: boolean;
};

export default function ProjectsPanel({
  projects,
  areas,
  selectedAreaId,
  onChangeArea,
  activeProjectId,
  onSelectProject,
  onCreateProject,
  isLoading,
}: ProjectsPanelProps) {
  const [isCreating, setIsCreating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleCreate = async () => {
    const name = window.prompt("Nome do novo projeto:");
    if (!name) {
      return;
    }
    try {
      setIsCreating(true);
      setError(null);
      await onCreateProject(name);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Nao foi possivel criar o projeto.");
    } finally {
      setIsCreating(false);
    }
  };

  const handleAreaChange = (event: ChangeEvent<HTMLSelectElement>) => {
    const value = event.target.value;
    if (value === "all") {
      onChangeArea("all");
    } else {
      onChangeArea(Number(value));
    }
  };

  return (
    <aside className="flex h-full w-full flex-col border-l border-slate-200 bg-white">
      <div className="flex items-center justify-between border-b border-slate-200 px-5 py-4">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">Projetos</h2>
          <p className="text-xs text-slate-500">Organize conversas e arquivos por projeto.</p>
        </div>
        <button
          onClick={handleCreate}
          disabled={isCreating}
          className="rounded-lg bg-indigo-600 px-3 py-2 text-xs font-medium text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {isCreating ? "Criando..." : "Novo"}
        </button>
      </div>

      <div className="flex items-center justify-between gap-3 border-b border-slate-200 px-5 py-3">
        <label className="text-xs font-medium text-slate-600" htmlFor="area-selector">
          Filtrar por area
        </label>
        <select
          id="area-selector"
          className="w-48 rounded-lg border border-slate-300 px-3 py-2 text-xs text-slate-700 focus:border-indigo-500 focus:outline-none"
          value={selectedAreaId}
          onChange={handleAreaChange}
        >
          <option value="all">Todas as areas</option>
          {areas.map((area) => (
            <option key={area.id} value={area.id}>
              {area.name}
            </option>
          ))}
        </select>
      </div>

      <div className="flex-1 overflow-y-auto px-3 py-4">
        {isLoading ? (
          <p className="text-sm text-slate-500">Carregando projetos...</p>
        ) : projects.length === 0 ? (
          <p className="text-sm text-slate-500">Crie o primeiro projeto para comecar.</p>
        ) : (
          <ul className="space-y-2">
            {projects.map((project) => {
              const isActive = project.id === activeProjectId;
              return (
                <li key={project.id}>
                  <button
                    onClick={() => onSelectProject(project.id)}
                    className={[
                      "w-full rounded-xl border px-4 py-3 text-left transition",
                      isActive
                        ? "border-indigo-500 bg-indigo-50 text-indigo-700 shadow-sm"
                        : "border-slate-200 hover:border-indigo-400 hover:bg-indigo-50/60",
                    ].join(" ")}
                  >
                    <p className="text-sm font-semibold">{project.name}</p>
                    <p className="text-xs text-slate-500">
                      {project.description || "Sem descricao"}
                    </p>
                  </button>
                </li>
              );
            })}
          </ul>
        )}

        {error && <p className="mt-3 text-xs text-red-600">{error}</p>}
      </div>
    </aside>
  );
}
