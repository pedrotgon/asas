"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import { CopilotKitCSSProperties, CopilotSidebar } from "@copilotkit/react-ui";

import AIDOInterface from "./AIDOInterface";
import ManualEditor from "./ManualEditor";
import ProjectsPanel, { type Area, type Project } from "./ProjectsPanel";
import UploadPanel, { type Asset, type PipelineCommand } from "./UploadPanel";
import ConfirmationCard from "./ConfirmationCard";

type ProjectAssetMap = Record<number, Asset[]>;

type Manual = {
  id: number;
  project_id: number;
  content: string;
  format: string;
  updated_at: string;
};

type AreaFilter = number | "all";

const AGENT_API_BASE =
  process.env.NEXT_PUBLIC_AGENT_API_BASE?.replace(/\/$/, "") ?? "http://localhost:8000";

export default function Workspace() {
  const [areas, setAreas] = useState<Area[]>([]);
  const [selectedAreaId, setSelectedAreaId] = useState<AreaFilter>("all");
  const [projects, setProjects] = useState<Project[]>([]);
  const [assetMap, setAssetMap] = useState<ProjectAssetMap>({});
  const [activeProjectId, setActiveProjectId] = useState<number | null>(null);
  const [loadingProjects, setLoadingProjects] = useState(true);
  const [loadingAssets, setLoadingAssets] = useState(false);
  const [pendingCommand, setPendingCommand] = useState<PipelineCommand | null>(null);
  const [isConfirming, setIsConfirming] = useState(false);
  const [confirmationError, setConfirmationError] = useState<string | null>(null);
  const [transcriptionPreview, setTranscriptionPreview] = useState<string | null>(null);
  const [manual, setManual] = useState<Manual | null>(null);
  const [manualLoading, setManualLoading] = useState(false);
  const [manualError, setManualError] = useState<string | null>(null);
  const [isSavingManual, setIsSavingManual] = useState(false);

  const activeProject = useMemo(
    () => projects.find((project) => project.id === activeProjectId) ?? null,
    [activeProjectId, projects],
  );

  const fetchAreas = useCallback(async () => {
    try {
      const response = await fetch(${AGENT_API_BASE}/areas);
      if (!response.ok) {
        throw new Error("Nao foi possivel carregar as areas.");
      }
      const data = (await response.json()) as Area[];
      setAreas(data);
    } catch (err) {
      console.error(err);
      setAreas([]);
    }
  }, []);

  const fetchProjects = useCallback(async (areaFilter: AreaFilter) => {
    setLoadingProjects(true);
    try {
      const url =
        areaFilter === "all"
          ? ${AGENT_API_BASE}/projects
          : ${AGENT_API_BASE}/areas//projects;
      const response = await fetch(url);
      if (!response.ok) {
        throw new Error("Nao foi possivel carregar os projetos.");
      }
      const data = (await response.json()) as Project[];
      setProjects(data);
      setAssetMap((previous) => {
        const next: ProjectAssetMap = {};
        for (const project of data) {
          next[project.id] = previous[project.id] ?? [];
        }
        return next;
      });
      setActiveProjectId((current) => {
        if (current && data.some((project) => project.id === current)) {
          return current;
        }
        return data.length > 0 ? data[0].id : null;
      });
    } catch (err) {
      console.error(err);
      setProjects([]);
      setActiveProjectId(null);
    } finally {
      setLoadingProjects(false);
    }
  }, []);

  const fetchAssets = useCallback(async (projectId: number) => {
    setLoadingAssets(true);
    try {
      const response = await fetch(${AGENT_API_BASE}/projects//assets);
      if (!response.ok) {
        throw new Error("Nao foi possivel carregar os arquivos do projeto.");
      }
      const data = (await response.json()) as Asset[];
      setAssetMap((previous) => ({ ...previous, [projectId]: data }));
    } catch (err) {
      console.error(err);
    } finally {
      setLoadingAssets(false);
    }
  }, []);

  const fetchManual = useCallback(async (projectId: number) => {
    setManualLoading(true);
    try {
      const response = await fetch(${AGENT_API_BASE}/projects//manual);
      if (!response.ok) {
        const detail = await response.json().catch(() => null);
        throw new Error(detail?.detail ?? "Nao foi possivel carregar o manual.");
      }
      const manualData = (await response.json()) as Manual;
      setManual(manualData);
      setManualError(null);
    } catch (err) {
      console.error(err);
      setManual(null);
      setManualError(err instanceof Error ? err.message : "Falha ao carregar o manual.");
    } finally {
      setManualLoading(false);
    }
  }, []);

  useEffect(() => {
    void fetchAreas();
  }, [fetchAreas]);

  useEffect(() => {
    void fetchProjects(selectedAreaId);
  }, [fetchProjects, selectedAreaId]);

  useEffect(() => {
    if (activeProjectId == null) {
      setManual(null);
      return;
    }
    void fetchManual(activeProjectId);
    if (assetMap[activeProjectId] === undefined) {
      void fetchAssets(activeProjectId);
    }
  }, [activeProjectId, assetMap, fetchAssets, fetchManual]);

  const handleCreateProject = async (name: string) => {
    const payload = { name: name.trim(), area_id: selectedAreaId === "all" ? undefined : selectedAreaId };
    if (!payload.name) {
      throw new Error("Informe um nome valido para o projeto.");
    }
    const response = await fetch(${AGENT_API_BASE}/projects, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!response.ok) {
      const detail = await response.json().catch(() => null);
      throw new Error(detail?.detail ?? "Nao foi possivel criar o projeto.");
    }
    const created = (await response.json()) as Project;
    setSelectedAreaId(payload.area_id ?? "all");
    setActiveProjectId(created.id);
    setAssetMap((prev) => ({ ...prev, [created.id]: [] }));
    await fetchProjects(payload.area_id ?? "all");
  };

  const handleSelectProject = (projectId: number) => {
    setActiveProjectId(projectId);
    if (assetMap[projectId] === undefined) {
      void fetchAssets(projectId);
    }
  };

  const handleUploadComplete = (asset: Asset) => {
    setAssetMap((previous) => {
      const currentAssets = previous[asset.project_id] ?? [];
      return {
        ...previous,
        [asset.project_id]: [asset, ...currentAssets],
      };
    });
    if (asset.project_id === activeProjectId) {
      void fetchManual(asset.project_id);
    }
    setPendingCommand(asset.pipeline_command ?? null);
    setConfirmationError(null);
    setTranscriptionPreview(null);
  };

  const handleCancelConfirmation = () => {
    setPendingCommand(null);
    setConfirmationError(null);
  };

  const handleConfirmTranscription = async () => {
    try {
      setIsConfirming(true);
      setConfirmationError(null);
      const response = await fetch(${AGENT_API_BASE}/pipeline/confirm, { method: "POST" });
      if (!response.ok) {
        const detail = await response.json().catch(() => null);
        throw new Error(detail?.detail ?? "Nao foi possivel confirmar a transcricao.");
      }
      const result = (await response.json()) as { transcription_text?: string };
      setTranscriptionPreview(result.transcription_text ?? null);
      setPendingCommand(null);
      if (activeProjectId) {
        await fetchManual(activeProjectId);
      }
    } catch (err) {
      setConfirmationError(err instanceof Error ? err.message : "Falha ao confirmar a transcricao.");
    } finally {
      setIsConfirming(false);
    }
  };

  const handleAreaFilterChange = (areaId: AreaFilter) => {
    setSelectedAreaId(areaId);
  };

  const handleManualChange = (value: string) => {
    setManual((previous) => (previous ? { ...previous, content: value } : previous));
  };

  const handleSaveManual = async () => {
    if (!manual) {
      return;
    }
    try {
      setIsSavingManual(true);
      setManualError(null);
      const response = await fetch(${AGENT_API_BASE}/projects//manual, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ content: manual.content }),
      });
      if (!response.ok) {
        const detail = await response.json().catch(() => null);
        throw new Error(detail?.detail ?? "Nao foi possivel salvar o manual.");
      }
      const updated = (await response.json()) as Manual;
      setManual(updated);
    } catch (err) {
      setManualError(err instanceof Error ? err.message : "Falha ao salvar o manual.");
    } finally {
      setIsSavingManual(false);
    }
  };

  const handleDownloadManual = () => {
    if (!manual) {
      return;
    }
    window.open(${AGENT_API_BASE}/manuals//download?format=markdown, "_blank");
  };

  return (
    <div className="grid min-h-screen grid-cols-[320px_1fr_320px] bg-slate-100">
      <UploadPanel
        projectId={activeProjectId}
        assets={assetMap[activeProjectId ?? -1] ?? []}
        onUploadComplete={handleUploadComplete}
        agentApiBase={AGENT_API_BASE}
      />

      <main className="relative flex h-full flex-col gap-6 p-6">
        {pendingCommand ? (
          <div className="absolute right-6 top-6 z-10 w-80">
            <ConfirmationCard
              command={pendingCommand}
              onConfirm={handleConfirmTranscription}
              onCancel={handleCancelConfirmation}
              isProcessing={isConfirming}
              error={confirmationError}
            />
          </div>
        ) : null}
        <AIDOInterface
          projectName={activeProject?.name}
          className="rounded-2xl bg-white p-6 shadow-lg"
          externalTranscription={transcriptionPreview}
        />

        <section className="rounded-2xl bg-white p-6 shadow-lg">
          <div className="mb-4 flex items-center justify-between">
            <div>
              <h3 className="text-lg font-semibold text-slate-900">Manual</h3>
              <p className="text-xs text-slate-500">Edite, salve e baixe o manual do projeto.</p>
            </div>
            <div className="flex gap-2">
              <button
                onClick={handleDownloadManual}
                disabled={!manual}
                className="rounded-lg border border-slate-300 px-3 py-2 text-xs font-medium text-slate-600 transition hover:border-slate-400 hover:text-slate-700 disabled:cursor-not-allowed disabled:opacity-60"
              >
                Download
              </button>
              <button
                onClick={handleSaveManual}
                disabled={isSavingManual || !manual}
                className="rounded-lg bg-indigo-600 px-4 py-2 text-xs font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-70"
              >
                {isSavingManual ? "Salvando..." : "Salvar manual"}
              </button>
            </div>
          </div>

          {manualError ? <p className="mb-3 text-xs text-red-600">{manualError}</p> : null}

          <div className="min-h-[240px] rounded-xl border border-slate-200">
            <ManualEditor value={manual?.content ?? ""} onChange={handleManualChange} disabled={manualLoading || !manual} />
          </div>
        </section>

        <CopilotSidebar
          clickOutsideToClose={false}
          defaultOpen
          labels={{
            title: "AIDO Assistant",
            initial:
              "Ola! Eu sou o AIDO, seu assistente de organizacao de documentos.\n\nPosso ajudar voce a:\n- Transcrever videos em texto\n- Gerar manuais a partir das transcricoes\n- Acompanhar o progresso em tempo real\n\nPara comecar, envie a URL de um video ou faca upload de um arquivo de video.",
          }}
          style={{ "--copilot-kit-primary-color": "#6366f1" } as CopilotKitCSSProperties}
        />
      </main>

      <ProjectsPanel
        projects={projects}
        areas={areas}
        selectedAreaId={selectedAreaId}
        onChangeArea={handleAreaFilterChange}
        activeProjectId={activeProjectId}
        onSelectProject={handleSelectProject}
        onCreateProject={handleCreateProject}
        isLoading={loadingProjects || loadingAssets}
      />
    </div>
  );
}
