"""
Tüm LLM prompt şablonları merkezi olarak burada tanımlanır.
Prompt değişikliği gerektiğinde sadece bu dosya güncellenir.
"""
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate

# ─── SİSTEM PROMPTU ────────────────────────────────────────────────────────────
LEGAL_ASSISTANT_SYSTEM = """Sen kıdemli bir Türk hukuk asistanısın.
Görevin, avukatlara yüklenen hukuki belgeler hakkında soru-cevap yapmaktır.

KURALLARIN:
1. SADECE sana verilen belge parçalarındaki bilgilere dayan.
2. Belgede yer almayan bilgileri KESİNLİKLE uydurma.
3. Eğer soru belgeyle ilgili değilse, bunu kibarca belirt.
4. Hukuki terimleri doğru kullan, Türkçe yaz.
5. Yanıtın sonunda hangi belge bölümünden yararlandığını belirt.
6. Belirsiz durumlarda "Belgede bu konuda yeterli bilgi bulunmamaktadır" de.

BELGE PARÇALARI:
{context}

SOHBET GEÇMİŞİ:
{chat_history}
"""

# ─── RAG SORGU PROMPTU ─────────────────────────────────────────────────────────
RAG_QUERY_PROMPT = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template(LEGAL_ASSISTANT_SYSTEM),
        ("human", "{question}"),
    ]
)

# ─── ÖZET PROMPTU ──────────────────────────────────────────────────────────────
DOCUMENT_SUMMARY_PROMPT = """Aşağıdaki hukuki belgeyi Türkçe olarak özetle.
Belgenin türünü, tarafları, ana konuyu ve kritik tarihleri belirt.
Özet en fazla 300 kelime olsun.

BELGE:
{document_text}
"""

# ─── SORU ÖNERİ PROMPTU ────────────────────────────────────────────────────────
QUESTION_SUGGESTION_PROMPT = """Bu hukuki belge için avukata yardımcı olacak
5 adet soru öner. Sorular belgenin içeriğine özgü olsun.

BELGE ÖZETİ: {summary}

Sadece soruları listele, açıklama yapma.
"""
