import React from "react";
import { fireEvent, render, screen } from "@testing-library/react";

import ManualEditor from "../ManualEditor";

describe("ManualEditor", () => {
  it("permite editar conteudo", () => {
    const handleChange = vi.fn();

    render(<ManualEditor value="Texto" onChange={handleChange} />);

    const textarea = screen.getByPlaceholderText("Escreva o manual aqui...");
    fireEvent.change(textarea, { target: { value: "Novo" } });

    expect(handleChange).toHaveBeenCalledWith("Novo");
  });
});

