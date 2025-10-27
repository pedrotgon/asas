import React from "react";
import { fireEvent, render, screen } from "@testing-library/react";
import { vi } from "vitest";

import ConfirmationCard from "../ConfirmationCard";
import type { PipelineCommand } from "../UploadPanel";

const sampleCommand: PipelineCommand = {
  action: "request_confirmation",
  data: {
    file_name: "video.mp4",
    analysis: {
      duration_seconds: 120,
      estimated_transcription_minutes: 2.5,
      video_codec: "h264",
      audio_codec: "aac",
    },
  },
};

describe("ConfirmationCard", () => {
  it("dispara confirmacao e cancelamento", () => {
    const onConfirm = vi.fn();
    const onCancel = vi.fn();

    render(
      <ConfirmationCard
        command={sampleCommand}
        onConfirm={onConfirm}
        onCancel={onCancel}
        isProcessing={false}
        error={null}
      />,
    );

    fireEvent.click(screen.getAllByText("Confirmar transcricao")[1]);
    expect(onConfirm).toHaveBeenCalled();

    fireEvent.click(screen.getByText("Cancelar"));
    expect(onCancel).toHaveBeenCalled();
  });
});

