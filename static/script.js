async function realizarCalculo(operacao) {
    const num1 = document.getElementById('num1').value;
    const num2 = document.getElementById('num2').value;
    const resultContainer = document.getElementById('result-container');
    const resultValue = document.getElementById('result-value');

    if (!num1 || !num2) {
        alert("Por favor, preencha os dois números.");
        return;
    }

    try {
        const response = await fetch('/calcular', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                num1: num1,
                num2: num2,
                operacao: operacao
            }),
        });

        const data = await response.json();

        if (response.ok) {
            resultValue.innerText = data.resultado;
            resultValue.style.color = "#4ade80"; // Verde para sucesso
            resultContainer.classList.remove('hidden');
        } else {
            resultValue.innerText = data.error || "Erro";
            resultValue.style.color = "#f87171"; // Vermelho para erro
            resultContainer.classList.remove('hidden');
        }
    } catch (error) {
        console.error('Erro:', error);
        alert("Ocorreu um erro ao conectar com o servidor.");
    }
}
