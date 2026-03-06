import React from "react";

interface SuggestedQuestionsProps {
  questions: string[];
  onSelect: (question: string) => void;
}

export const SuggestedQuestions: React.FC<SuggestedQuestionsProps> = ({
  questions,
  onSelect,
}) => {
  if (!questions || questions.length === 0) return null;

  return (
    <div className="mb-4">
      <h4 className="text-xs font-semibold text-anthracite-500 dark:text-anthracite-400 uppercase tracking-wider mb-2">
        Önerilen Sorular
      </h4>
      <div className="flex flex-wrap gap-2">
        {questions.map((q, idx) => (
          <button
            key={idx}
            onClick={() => onSelect(q)}
            className="text-xs px-3 py-1.5 rounded-lg border border-anthracite-200 dark:border-navy-600 
                       hover:bg-navy-50 dark:hover:bg-navy-700 text-anthracite-700 dark:text-anthracite-300
                       transition-colors duration-200"
          >
            {q}
          </button>
        ))}
      </div>
    </div>
  );
};
