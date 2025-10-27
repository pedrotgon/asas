"use client";

import { useMemo } from "react";
import { useCoAgent } from "@copilotkit/react-core";

type AgentState = {
  video_url: string | null;
  transcription_text: string | null;
  manual_content: string | null;
  status: string;
  progress: number;
};

type Props = {
  projectName?: string | null;
  className?: string;
  externalTranscription?: string | null;
};

const statusLabels: Record<string, string> = {
  idle: "Aguardando",
  processing: "Processando",
  transcribed: "Transcricao concluida",
  completed: "Manual finalizado",
  error: "Erro",
};

const statusColors: Record<string, string> = {
  idle: "bg-gray-100 text-gray-700",
  processing: "bg-blue-100 text-blue-700",
  transcribed: "bg-yellow-100 text-yellow-700",
  completed: "bg-green-100 text-green-700",
  error: "bg-red-100 text-red-700",
};

export default function AIDOInterface({ projectName, className, externalTranscription }: Props) {
  const { state } = useCoAgent<AgentState>({
    name: "aido_agent",
    initialState: {
      video_url: null,
      transcription_text: null,
      manual_content: null,
      status: "idle",
      progress: 0.0,
    },
  });

  const status = state?.status ?? "idle";
  const statusBadge = statusColors[status] ?? statusColors.idle;
  const statusText = statusLabels[status] ?? statusLabels.idle;

  const transcriptionText = state?.transcription_text ?? externalTranscription ?? null;

  const sections = useMemo(() => {
    const items: Array<{
      title: string;
      body: JSX.Element;
      visible: boolean;
    }> = [
      {
        title: "Video processado",
        visible: Boolean(state?.video_url),
        body: (
          <div className="rounded-lg bg-gray-50 p-4">
            <p className="mb-1 text-sm font-medium text-gray-600">URL do video:</p>
            <p className="break-all text-indigo-600">{state?.video_url}</p>
          </div>
        ),
      },
      {
        title: "Transcricao",
        visible: Boolean(transcriptionText),
        body: (
          <div className="max-h-64 overflow-y-auto rounded-lg bg-gray-50 p-4">
            <p className="whitespace-pre-wrap text-gray-700">{transcriptionText}</p>
          </div>
        ),
      },
      {
        title: "Manual gerado",
        visible: Boolean(state?.manual_content),
        body: (
          <>
            <div className="max-h-96 overflow-y-auto rounded-lg bg-gradient-to-br from-indigo-50 to-purple-50 p-6">
              <pre className="whitespace-pre-wrap font-sans text-gray-800">{state?.manual_content}</pre>
            </div>
            <div className="mt-4 flex gap-3">
              <button className="rounded-lg bg-indigo-600 px-4 py-2 text-white transition-colors hover:bg-indigo-700">
                Baixar manual
              </button>
              <button className="rounded-lg bg-gray-200 px-4 py-2 text-gray-700 transition-colors hover:bg-gray-300">
                Revisar manual
              </button>
            </div>
          </>
        ),
      },
    ];
    return items.filter((item) => item.visible);
  }, [state?.manual_content, state?.transcription_text, state?.video_url]);

  return (
    <div
      className={[
        "flex h-full flex-col gap-6 overflow-y-auto bg-gradient-to-br from-blue-50 to-indigo-100 p-6",
        className ?? "",
      ].join(" ")}
    >
      <header className="rounded-2xl bg-white p-6 shadow-lg">
        <div className="mb-2 flex items-center justify-between gap-4">
          <div className="flex items-center gap-4">
            <div className="flex h-14 w-14 items-center justify-center rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600">
              <span className="text-2xl font-semibold text-white">AI</span>
            </div>
            <div>
              <h1 className="text-2xl font-bold text-gray-900">AIDO</h1>
              <p className="text-sm text-gray-600">Assistente para organizacao de documentos</p>
            </div>
          </div>
          <div className="text-right text-sm text-gray-500">
            <p>Projeto ativo</p>
            <p className="font-medium text-gray-800">{projectName ?? "Nenhum selecionado"}</p>
          </div>
        </div>
        <div className="mt-4 flex flex-wrap items-center gap-3">
          <span className="text-sm text-gray-600">Status:</span>
          <span className={`rounded-full px-3 py-1 text-sm font-medium ${statusBadge}`}>{statusText}</span>
          {state?.progress !== undefined && state.progress > 0 && (
            <div className="flex items-center gap-2 text-sm text-gray-600">
              <span>Progresso</span>
              <div className="h-2 w-32 rounded-full bg-gray-200">
                <div
                  className="h-2 rounded-full bg-gradient-to-r from-indigo-500 to-purple-600 transition-all duration-500"
                  style={{ width: `${Math.round(state.progress * 100)}%` }}
                />
              </div>
              <span className="font-medium text-gray-800">{Math.round(state.progress * 100)}%</span>
            </div>
          )}
        </div>
      </header>

      {sections.length === 0 ? (
        <section className="flex flex-1 flex-col items-center justify-center rounded-2xl bg-white p-12 text-center shadow-lg">
          <div className="mb-4 text-4xl font-semibold text-indigo-600">Bem-vindo</div>
          <h3 className="mb-2 text-2xl font-semibold text-gray-900">Nenhum video processado ainda</h3>
          <p className="mb-6 max-w-md text-gray-600">
              Use a barra lateral de chat para enviar um video para processamento e acompanhe o progresso aqui.
          </p>
          <div className="inline-flex items-center gap-2 text-indigo-600">
              <span className="animate-bounce text-lg">-&gt;</span>
            <span className="font-medium">Converse com o AIDO e comece agora</span>
          </div>
        </section>
      ) : (
        sections.map((section) => (
          <section key={section.title} className="rounded-2xl bg-white p-6 shadow-lg">
            <h2 className="mb-4 text-xl font-semibold">{section.title}</h2>
            {section.body}
          </section>
        ))
      )}
    </div>
  );
}



