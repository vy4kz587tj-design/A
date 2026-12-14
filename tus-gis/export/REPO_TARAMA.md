# GitHub repo taraması — TUS soru hattı ve Claude verimi için

Taranan: listede 441 repo (426'lık liste + kullanıcının gönderdiği 21 + kurulum ajanının seçtikleri) + GitHub genelinde 117 yeni aday.
Her repo tek tek değerlendirildi; açıklaması zayıf 88 reponun README'si ayrıca okundu.

**Sonuç (liste):** ✅ işe yarar 27 · 🟡 belki 87 · ❌ yaramaz 327

Ölçüt: ✅ = hedefe doğrudan katkı, ücretsiz, bu bulut ortamında (GPU/Docker yok) çalışır · 🟡 = katkı var ama GPU/Docker/ücretli API/ağır kurulum ister ya da dolaylı · ❌ = ilgisiz

## Benim önerim — senin hedeflerin için en işe yarayanlar

**Kuruldu ve kullanılıyor**
- microsoft/markitdown — PowerPoint/Word slaytı metne çevirir (`bin/metin.py`).
- firecrawl/pdf-inspector — taranmış sayfaları bulur, yalnız onları OCR'latır (14 destede resim sayfası vardı; artık soru yazarı ve hakemler bu sayfaları görüyor).
- multica-ai/andrej-karpathy-skills, obra/superpowers (verification-before-completion), nidhinjs/prompt-master — Claude'un hata yapmaması ve Gemini promptları için, aktif skill.

**Sıradaki adaylar (soru hattı)**
- Dicklesworthstone/llm_aided_ocr — taranmış Türkçe soru bankalarının bozuk OCR'ını LLM ile düzeltir (Faz 2 için).
- raine/anki-llm + kerrickstaley/genanki — sorulardan iPad'de açılan Anki destesi.
- pymupdf/PyMuPDF — SS kırpma/kırmızı ok çizimini hızlandırır.
- vectifyai/pageindex — banka sorusunun cevabının slaytta hangi sayfada olduğunu bulur.
- nbalepur/BenchMarker, bio-nlp/MedQG (yöntem) — soru kusuru (ipucu, çift cevap) tespiti; kapıya eklendi/eklenecek.

**Claude verimi / ücretsiz kota**
- tashfeenahmed/freellmapi, diegosouzapw/omniroute, mnfst/awesome-free-llm-apis — Gemini kotası dolunca ücretsiz yedek model.
- rtk-ai/rtk, mksglu/context-mode — token tasarrufu (hook/MCP kurulumu ister; ayar değiştirdiği için ayrıca karar).

## ✅ İşe yarar

| Repo | Ne işe yarar | Ücretsiz mi / gereksinim |
|---|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Spec/plan/test/review disiplini skill'leri Claude Code'un daha az hata yapmasını sağlar. | Ücretsiz, md skill; kurulum yok |
| [affaan-m/ecc](https://github.com/affaan-m/ecc) | Hafıza, test, inceleme ve güvenlik skill/hook paketi; Claude Code'u hızlandırır (zaten kütüphanede olan ECC). | Ücretsiz, npm/md |
| [andrewyng/aisuite](https://github.com/andrewyng/aisuite) | Tek Python arayüzüyle Gemini dahil birçok LLM'i çağırır; soru üretimi/doğrulaması için ücretsiz Gemini anahtarını yönlendirme ve yedekleme kolaylaşır. | Ücretsiz (MIT), pip; Gemini ücretsiz anahtarı yeterli |
| [anthropics/skills](https://github.com/anthropics/skills) | Resmî pdf/docx/xlsx/pptx/skill-creator becerileri; PDF, Anki/özet çıktısı ve yeni beceri yazımı için doğrudan işe yarar. | Ücretsiz, SKILL.md kopyalama; ek kurulum yok |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Ajanın önce yapılacak işi söyleyip numaralı adımlarla yanıtlamasını sağlayan küçük skill; iPad'den okunaklı çıktı verir. | Ücretsiz, md skill |
| [diegosouzapw/omniroute](https://github.com/diegosouzapw/omniroute) | 352 sağlayıcı (154 ücretsiz katman), kota bitince otomatik fallback ve %15-95 token tasarrufu; Gemini ücretsiz kotasını yöneten ücretsiz LLM gateway. | Ücretsiz; Node, yerel çalışır (zaten kütüphanede) |
| [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail) | Ajana "yalnız gerekeni yaz" kuralını öğretir; daha az kod ve token harcatır. | Ücretsiz, md skill |
| [firecrawl/pdf-inspector](https://github.com/firecrawl/pdf-inspector) | Metin tabanlı PDF'leri OCR'sız temiz Markdown'a çevirir ve taranmış olanları ayırt eder; slayt/banka PDF'lerinde OCR yükünü azaltır. | Ücretsiz, Rust/Python/Node (pip/npm/cargo), API yok |
| [garrytan/gstack](https://github.com/garrytan/gstack) | Claude Code'a inceleme/test/güvenlik slash komutları ekler (zaten beceri kütüphanesinde var); hatayı azaltır. | Ücretsiz; zaten kurulu pakette |
| [graphify-labs/graphify](https://github.com/graphify-labs/graphify) | Kod/belgeleri ajanın sorgulayabileceği bilgi haritasına çevirir; Claude'un repoyu her seferinde baştan okumasını (token) azaltır. | Ücretsiz skill |
| [juliusbrussee/caveman](https://github.com/juliusbrussee/caveman) | Claude Code'un daha az token harcamasını sağlayan skill/proxy; kod birebir kalır, doğrudan hedef (4). | Ücretsiz, açık kaynak |
| [mattpocock/skills](https://github.com/mattpocock/skills) | tdd/grill-me/triage skill'leri Claude Code'un daha az hatayla çalışmasını sağlar. | Ücretsiz; skill dosyaları |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | Slayt PDF/PPTX/DOCX dosyalarını LLM'e uygun Markdown'a çevirir, slayt metni çıkarmada doğrudan işe yarar. | Ücretsiz; pip, CPU yeter |
| [microsoft/playwright](https://github.com/microsoft/playwright) | Slayt/HTML çıktısından ekran görüntüsü alıp render doğrulaması yapar. | Ücretsiz; pip/npm, tarayıcı indirme ağı gerekir |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | MCP sandbox ile context window'u küçültüp Claude Code token tüketimini azaltır. | Ücretsiz; Node/MCP |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | Karpathy gözlemli tek CLAUDE.md ile Claude Code hatalarını azaltır (karpathy-guidelines zaten kurulu). | Ücretsiz; tek dosya |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | Token israfı olmadan doğru prompt yazan beceri; soru üretim ve LLM-yargıç prompt'larını iyileştirir (zaten kurulu). | Ücretsiz, tek SKILL.md |
| [nvidia/skillspector](https://github.com/nvidia/skillspector) | 540'a yakın skill kurulmadan önce prompt injection ve gizli komut taraması yapar. | Ücretsiz; Python, LLM analizi opsiyonel |
| [obra/superpowers](https://github.com/obra/superpowers) | Tasarım, plan, testli geliştirme skill'leri; Claude Code hatasını azaltır (zaten kurulu). | Ücretsiz; skill |
| [obra/superpowers-marketplace](https://github.com/obra/superpowers-marketplace) | Superpowers (TDD, hata ayıklama, doğrulama) eklentilerini sunar; az hatayla çalışma hedefine uygun, github paketinde zaten var. | Ücretsiz, /plugin marketplace add |
| [opencv/opencv](https://github.com/opencv/opencv) | Taranmış sayfa ön işleme ve slayt bölgesi kırpma/işaretleme için görüntü kütüphanesi (OCR kalitesini artırır). | Ücretsiz; pip opencv-python, CPU |
| [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | Claude Code'un okuduğu test/diff/log çıktısını sıkıştırıp token harcamasını düşüren tek Rust binary'si. | Ücretsiz; cargo/binary, ek API yok |
| [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | Subagent, CLAUDE.md ve orkestrasyon en iyi pratikleri; Claude Code'u daha az hata/token ile kullanma rehberi. | Ücretsiz; sadece okunur |
| [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | Onlarca sağlayıcının ücretsiz LLM kotasını tek OpenAI uyumlu uçta toplar; Gemini anahtarıyla toplu soru üretiminde kota/yedekleme sağlar. | Ücretsiz; Node self-host (ortamda yalnız googleapis erişilebilir) |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | Planı/konuyu etkileşimli tek dosya HTML diyagram veya özete çeviren ücretsiz skill; iPad'de açılan çalışma özetleri için uygun. | Ücretsiz skill |
| [vectifyai/pageindex](https://github.com/vectifyai/pageindex) | Vektörsüz, içindekiler ağacıyla çalışan RAG; slayt PDF'inde cevabın geçtiği sayfayı bulup soru/SS doğrulamasına yardım eder. | Ücretsiz Python; LLM anahtarı (Gemini ile olur) |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | `npx skills add` ile beceri paketlerini arayıp kurar; Claude Code beceri keşfini hızlandırır. | Ücretsiz, Node (npx), github erişimi yeterli |

## 🟡 Belki (koşullu)

| Repo | Ne işe yarar | Ücretsiz mi / gereksinim |
|---|---|---|
| [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | Çoklu agent Python çatısı; soru üretim pipeline'ı orkestrasyonuna uyarlanabilir ama ağır. | Ücretsiz çatı; LLM API anahtarı (Gemini olur) |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Git diff'lerini LLM ile inceler; pipeline kodunu (bin/*.py) gözden geçirmek için kullanılabilir. | Ücretsiz CLI; LLM API anahtarı |
| [alishahryar1/free-claude-code](https://github.com/alishahryar1/free-claude-code) | Claude Code'u NVIDIA NIM gibi ücretsiz sağlayıcılara yönlendiren proxy; ama NIM/OpenRouter hostları ağ izin listesinde yok. | Ücretsiz ama ağ erişimi (nvidia vb.) gerekir |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | Açık kaynak terminal coding agent; ücretsiz modellerle Claude Code'a alternatif ama mevcut ajan zaten var. | Ücretsiz; sağlayıcı anahtarı |
| [antvis/infographic](https://github.com/antvis/infographic) | Metinden infografik üretir (özet/tekrar kartları için olası); tarayıcı render gerektirir, PDF hattına entegrasyonu dolaylı. | Ücretsiz (npm); render için headless tarayıcı |
| [awslabs/cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Claude Code oturumlarını tmux'ta supervisor ile paralel dağıtır; çok slaytlı soru üretimini paralelleştirebilir ama kurulum ister. | Ücretsiz; tmux, Python |
| [backnotprop/plannotator](https://github.com/backnotprop/plannotator) | Ajan planlarını tarayıcıda işaretleyip geri gönderme aracı; iPad'de yerel tarayıcı sorunlu. | Ücretsiz; yerel çalışır |
| [blader/humanizer](https://github.com/blader/humanizer) | AI yazı izlerini siler; açıklama/özet metinlerini doğal yapmak için dolaylı işe yarar ama tıbbi doğruluk riski. | Ücretsiz, md skill |
| [bloopai/vibe-kanban](https://github.com/bloopai/vibe-kanban) | Claude Code ajanlarını kanban panosunda paralel yönetir; yerel/tarayıcı arayüzü ister. | Ücretsiz; Node, yerel sunucu |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | HTML+SVG diyagram skill'i; açıklamalara şema eklemek için dolaylı. | Ücretsiz, md skill |
| [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) | Kod tabanı grafını MCP ile verir; bin/*.py pipeline'ında token tasarrufu sağlayabilir ama proje küçük. | Ücretsiz, yerel |
| [composiohq/awesome-claude-skills](https://github.com/composiohq/awesome-claude-skills) | 1000+ beceri listesi; belge/PDF becerileri için keşif kaynağı ama doğrudan araç değil, birçoğu Composio (ücretli entegrasyon) gerektirir. | Liste ücretsiz; entegrasyonlar API anahtarı ister |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | Claude Code için hazır agent/komut/hook şablonları; seçmeli kullanılırsa kurulum süresini kısaltır. | Ücretsiz, npm |
| [deadinternetstudios/100x-engineer-skill](https://github.com/deadinternetstudios/100x-engineer-skill) | Küçük bloklara bölüp ikinci modelle doğrulayan skill; sıfır hata hedefine uyar ama ikinci model/API ister. | Ücretsiz skill; ek model gerekir |
| [earendil-works/pi](https://github.com/earendil-works/pi) | Genişletilebilir, hafif terminal coding agent; ücretsiz modellerle alternatif ajan olabilir. | Ücretsiz; sağlayıcı anahtarı |
| [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) | Hazır prompt koleksiyonu; soru üretim/özet promptlarına ilham olabilir ama dolaylı. | Ücretsiz; sadece metin |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | Web'i markdown'a çevirir; ağ kısıtlı, kendi sunucu/Docker veya ücretli API ister. | Self-host Docker / API anahtarı |
| [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | Web kazıma MCP'si; API anahtarı ve dış ağ gerektirir, slayt işine katkısı yok. | Ücretli/anahtarlı, ağ kısıtı |
| [fission-ai/openspec](https://github.com/fission-ai/openspec) | Claude Code için hafif spec-first akışı; hatayı azaltabilir ama ek yük getirir. | Ücretsiz; npm |
| [garrytan/gstack-evals](https://github.com/garrytan/gstack-evals) | Talimat/hook'ların hata ve token üzerindeki etkisini ölçen eval verisi; Claude Code verimliliği için bilgi, araç değil. | Ücretsiz, salt okuma |
| [gastownhall/beads](https://github.com/gastownhall/beads) | Ajana kalıcı görev/hafıza grafiği verir; uzun işlerde bağlam kaybını azaltır ama Dolt ister. | Ücretsiz; Dolt kurulumu |
| [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice) | Word/Excel/PDF'i yapay zekâyla düzenleyen ofis programı; masaüstü, iPad'de çalışmaz. | Ücretsiz; masaüstü |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | CPU'da küçük yerel model çalıştırır (OCR sonrası sınıflandırma vb.); GPU'suz yavaş. | Ücretsiz; derleme, model indirme (HF kapalı) |
| [github/spec-kit](https://github.com/github/spec-kit) | Ajana spec→plan→görev yapısı verir; dolaylı katkı. | Ücretsiz; Python |
| [google/ax](https://github.com/google/ax) | Ajan görevlerini sandbox'ta ölçekli çalıştıran Google aracı; erken aşama, Docker/bulut gerektirir. | Docker/bulut gerekir |
| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Tasarımı önceki bağlamı bilmeyen "taze gözle" inceleten plugin; hata azaltmaya dolaylı katkı. | Ücretsiz plugin |
| [googlechrome/modern-web-guidance](https://github.com/googlechrome/modern-web-guidance) | Modern web beceri seti; HTML artifact/Anki arayüzü yazarken küçük fayda. | Ücretsiz, SKILL dosyaları |
| [gradio-app/gradio](https://github.com/gradio-app/gradio) | Python ile hızlı web arayüzü; soru çözme/tekrar arayüzü yapılabilir ama bu ortamda barındırma yok. | Ücretsiz; pip |
| [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | Claude Code iş akışını planlı/görev odaklı yapar; dolaylı verimlilik katkısı. | Ücretsiz; npm |
| [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | Ajanlara öğrenen kalıcı hafıza sunar; oturumlar arası tekrarı azaltır ama sunucu/LLM ister. | Kendi sunucu; LLM anahtarı (Gemini ücretsiz olabilir) |
| [hkuds/cli-anything](https://github.com/hkuds/cli-anything) | Herhangi bir yazılımı ajan CLI'sine çevirir; dolaylı katkı. | Ücretsiz; Python |
| [hkuds/game-anything](https://github.com/hkuds/game-anything) | Çalışılan konuyu tarayıcıda oynanan oyuna çevirir; öğrenci tekrar çıktısına fikir verir, iPad'de açılır. | Ücretsiz; ajan gerekir |
| [hkuds/rag-anything](https://github.com/hkuds/rag-anything) | Slayt/tablo/görsel içeren belgeleri sorgulanabilir yapar (slayt-soru eşleştirme); LLM API ve ağır bağımlılık ister. | Gemini ücretsiz katmanı olabilir; ağır kurulum |
| [imbad0202/academic-research-skills](https://github.com/imbad0202/academic-research-skills) | Makale hattı ve sahte referans kontrolü; olgusal doğrulama fikri uyarlanabilir ama hedef makale değil. | Ücretsiz skill |
| [kagent-dev/kagent](https://github.com/kagent-dev/kagent) | Kubernetes ajan çatısı; hedefle ilgisiz. | Kubernetes gerekir |
| [kkkkhazix/khazix-skills](https://github.com/kkkkhazix/khazix-skills) | Çoklu model iş birliği ve araştırma raporu skill'leri; kısmen Claude verimliliğine katkı. | Ücretsiz skill |
| [lbjlaq/antigravity-manager](https://github.com/lbjlaq/antigravity-manager) | Antigravity/Gemini hesaplarını Anthropic-uyumlu proxy olarak sunar; hesap havuzu ve masaüstü kurulum gerektirir, ortamda zor. | Ücretsiz; hesap + ağ erişimi gerekir |
| [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | NotebookLM alternatifi: slayt PDF'lerinden sohbet/arama/podcast, çalışma çıktısı için fikir verir. | Ücretsiz yazılım; Docker + LLM anahtarı (Gemini olabilir), Docker yok |
| [lobehub/lobehub](https://github.com/lobehub/lobehub) | Çoklu ajan sohbet platformu; self-host/Docker ağırlıklı, hedefe doğrudan katkı yok. | Docker/hosting gerekir |
| [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | Büyük modelleri yerelde çalıştırma motoru; dolaylı, GPU/RAM ister. | Ücretsiz; GPU/RAM, bu ortamda yok |
| [manimcommunity/manim](https://github.com/manimcommunity/manim) | Python ile ders animasyonu üretir; kısa konu videoları için dolaylı. | Ücretsiz; ffmpeg/LaTeX/cairo ağır kurulum |
| [marcelscruz/public-apis](https://github.com/marcelscruz/public-apis) | Ücretsiz API listesi; ücretsiz LLM/OCR API aramak için kaynak olabilir. | Ücretsiz; yalnızca liste (ağ kısıtı) |
| [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | TypeScript ajan/iş akışı çatısı; orkestrasyon için olası ama Python hattına gereksiz ağır. | Ücretsiz; LLM anahtarı gerekir |
| [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) | Cursor skill yığınının Claude Code'a taşınmış hâli; iş akışı yönlendirme, superpowers ile örtüşür. | Ücretsiz; plugin |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | Üretken YZ dersleri; öğrenme kaynağı, dolaylı. | Ücretsiz; içerik |
| [microsoft/webwright](https://github.com/microsoft/webwright) | Python scriptle web görevi çözen tarayıcı agent'ı; dolaylı. | Ücretsiz; LLM anahtarı, ağ kısıtlı |
| [morluto/rea](https://github.com/morluto/rea) | Tersine mühendislik MCP aracı (kütüphanede zaten var); hedefe dolaylı. | Ücretsiz; kurulu paket |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | Çoklu agent ekip rolleri; orkestrasyon fikri, dolaylı. | Ücretsiz; prompt dosyaları |
| [multica-ai/multica](https://github.com/multica-ai/multica) | Kodlama ajanları için ortak pano; takım odaklı, tek kullanıcıya ağır. | Self-host (Docker) gerekir |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Konuyu son 30 günde özetleyen skill; ders içeriğine değil araştırmaya dolaylı. | Ücretsiz; bazı kaynaklar ağ kısıtlı |
| [nightly-labs/openbot](https://github.com/nightly-labs/openbot) | Claude Code/Gemini ajanlarını masaüstünde bir araya getirir; masaüstü uygulaması, bulut ortamda çalışmaz. | Masaüstü GUI gerekir |
| [niko1221/strata](https://github.com/niko1221/strata) | Büyük modelleri yerelde çalıştıran inference motoru; GPU gerekir. | GPU/masaüstü |
| [nousresearch/hermes-agent](https://github.com/nousresearch/hermes-agent) | Kendi skill'ini üreten agent platformu; fikir verir, ağır. | Ücretsiz; sunucu/LLM anahtarı |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Obsidian Markdown/Canvas skill'i; öğrenci not/özet çıktısı için dolaylı, Obsidian kullanılırsa. | Ücretsiz; skill |
| [ollama/ollama](https://github.com/ollama/ollama) | Yerel LLM çalıştırır; bu ortamda GPU yok, çok yavaş. | Ücretsiz; GPU önerilir |
| [ollama/ollama-js](https://github.com/ollama/ollama-js) | Yerel Ollama'ya JS istemcisi; ortamda Ollama sunucusu yok. | Ollama sunucusu gerekir |
| [ollama/ollama-python](https://github.com/ollama/ollama-python) | Yerel Ollama'ya Python istemcisi; GPU'suz 6 GB ortamda yerel model pratik değil. | Ollama sunucusu + model gerekir |
| [openai/codex](https://github.com/openai/codex) | OpenAI kodlama ajanı; ücretli hesap/API gerektirir, ikinci görüş ajanı olarak dolaylı. | Ücretli OpenAI hesabı |
| [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) | Claude Code içinden Codex ile kod incelemesi; ikinci göz olur ama OpenAI hesabı ister. | Codex hesabı |
| [openbmb/minicpm-ocr](https://github.com/openbmb/minicpm-ocr) | Taranmış PDF'leri Markdown'a çeviren OCR modeli; Türkçe belirsiz, GPU ister. | Ücretsiz; GPU, model indirme ağı |
| [opentodoapp/opentodo](https://github.com/opentodoapp/opentodo) | Çevrimdışı görev yöneticisi; tekrar planı için dolaylı. | Self-host |
| [openvinotoolkit/openvino.genai](https://github.com/openvinotoolkit/openvino.genai) | CPU'da küçük LLM çalıştırma; OCR/soru kalitesi için yetersiz, model indirme ağı kısıtlı. | Ücretsiz; HF model indirme gerekir |
| [openvinotoolkit/openvino_notebooks](https://github.com/openvinotoolkit/openvino_notebooks) | CPU üzerinde OCR/ASR vb. örnek not defterleri; model indirme ve disk (~6 GB) sorunu. | Ücretsiz; model indirme gerekir |
| [panniantong/agent-reach](https://github.com/panniantong/agent-reach) | Ajana X/Reddit/YouTube okuma erişimi verir; ağ izin listesi bu siteleri engelliyor, ders slaytlarıyla ilgisi zayıf. | Ücretsiz; ağ erişimi gerekir |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | Agent ekibi yönetim uygulaması; orkestrasyon fikri, ağır. | Self-host |
| [pola-rs/polars](https://github.com/pola-rs/polars) | Hızlı DataFrame; soru JSON/banka verisini işlemek için pandas alternatifi, zorunlu değil. | Ücretsiz; pip |
| [polars-inc/skills](https://github.com/polars-inc/skills) | Polars beceri seti; soru bankası verisi için küçük hızlanma, zorunlu değil. | Ücretsiz, SKILL.md |
| [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer) | HTML'den PDF/ekran görüntüsü alabilir, playwright zaten daha uygun. | Ücretsiz; Chromium indirme |
| [ranxianglei/billion-context](https://github.com/ranxianglei/billion-context) | Coding agent ile API arasında konuşmayı özetleyip token harcamasını düşüren proxy; uzun oturumlar için faydalı. | Ücretsiz (npm); kendi API anahtarın gerekir |
| [rindig/icm-architect](https://github.com/rindig/icm-architect) | Klasör+markdown ile agent iş akışı kuran skill; slayt-soru pipeline'ını düzenlemeye dolaylı fayda. | Ücretsiz skill |
| [ripienaar/free-for-dev](https://github.com/ripienaar/free-for-dev) | Ücretsiz servis listesi; ücretsiz OCR/LLM/barındırma seçeneği ararken başvuru kaynağı. | Ücretsiz liste |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | Claude Code'a swarm, hook ve hafıza ekleyen meta-harness; güçlü ama karmaşık ve token yiyebilir. | Ücretsiz; ağır kurulum |
| [shubhamsaboo/awesome-llm-apps](https://github.com/shubhamsaboo/awesome-llm-apps) | RAG ve agent örnek uygulamaları; slayt-RAG fikirleri için örnek kod kaynağı. | Ücretsiz; çoğu ücretli API ister |
| [stablyai/orca](https://github.com/stablyai/orca) | Birden çok CLI agent'ı tek yerden yöneten agent IDE; iPad'den kullanım için dolaylı. | Masaüstü uygulama |
| [swe-agent/mini-swe-agent](https://github.com/swe-agent/mini-swe-agent) | ~100 satırlık, bash-only, hafif ve token-tasarruflu agent; Gemini gibi modellerle ücretsiz ikinci bir kodlama agent'ı olabilir. | Ücretsiz; pip, LLM anahtarı gerekir |
| [tencent/loopforge](https://github.com/tencent/loopforge) | Ajan iş akışlarını LOOP olarak kaydeder; Docker gerektirir. | Docker gerekir |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Claude Code oturumları arası bağlamı saklayıp geri veren hafıza eklentisi; tekrar açıklamayı azaltır. | Ücretsiz; arka plan servisi, sıkıştırma için LLM ister |
| [thu-maic/openmaic](https://github.com/thu-maic/openmaic) | Belge/konudan yapay zekâ öğretmenli interaktif ders üretir; öğrenci çalışma çıktısı için ilginç ama LLM anahtarı ve kurulum ister. | Ücretsiz kod; LLM API, ağır kurulum |
| [tobi/qmd](https://github.com/tobi/qmd) | Markdown/notları BM25+vektör ile yerelde arayan CLI; slayt metinleri/OCR çıktılarını eşleştirmede işe yarar ama GGUF model indirmesi gerekir. | Ücretsiz; modeller HF'den (erişim kısıtlı), CPU yavaş |
| [toeverything/affine](https://github.com/toeverything/affine) | Notion alternatifi not uygulaması; özet/tekrar notu için kullanılabilir ama bulutta çalışmaz. | Self-host/masaüstü |
| [upstash/context7](https://github.com/upstash/context7) | Güncel kütüphane dokümanını agent'a verir (ReportLab, pdfplumber hataları azalır) ama context7 sunucusu bu ortamda kapalı olabilir. | Ücretsiz katman; ağ erişimi kısıtlı |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Vercel odaklı beceriler; hedefle ilgisiz, yalnız beceri yapısı örneği. | Ücretsiz |
| [vikhyat/moondream](https://github.com/vikhyat/moondream) | Küçük görüntü anlama modeli; taranmış sayfaları/slaytları tarif edebilir ama ağırlık indirmesi (HF) kısıtlı, CPU yavaş. | Ücretsiz; model indirme/GPU önerilir |
| [weave-os/router](https://github.com/weave-os/router) | İstek başına model seçerek maliyet/token düşüren proxy; Gemini destekli ama ek kurulum ve anahtar ister. | Kendi sunucu; API anahtarları |
| [wentong2022-arch/flowforge-skill](https://github.com/wentong2022-arch/flowforge-skill) | Doğal dilden draw.io diyagramı üreten skill; ders şemaları için dolaylı fayda. | Ücretsiz skill |
| [wshobson/agents](https://github.com/wshobson/agents) | 93 plugin/agent/skill koleksiyonu; birkaçı iş akışına uyarlanabilir ama çoğu bağlamı şişirir. | Ücretsiz; seçici kurulum |
| [x1xhlol/system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | Cursor/Devin vb. sistem prompt'ları; kendi beceri ve orkestrasyon tasarımı için ilham, doğrudan katkı yok. | Ücretsiz, salt okuma |

## 🔎 Listede olmayan, GitHub genelinde bulunanlar

| Repo | Yıldız | Karar | Ne işe yarar | Ücretsiz mi / gereksinim |
|---|---|---|---|---|
| [dicklesworthstone/llm_aided_ocr](https://github.com/dicklesworthstone/llm_aided_ocr) | 3014 | ✅ | Tesseract çıktısını LLM ile düzeltip parçalara böler; taranmış Türkçe banka OCR temizliği için uygun. Sağlayıcı yalnız OpenAI veya Claude (ya da yerel llama.cpp, GPU'suz çok yavaş); Gemini için OpenAI-uyumlu uç noktaya kodda base_url ayarlanmalı. | MIT (OpenAI/Anthropic eki); tesseract + API anahtarı |
| [drona23/claude-token-efficient](https://github.com/drona23/claude-token-efficient) | 6293 | ✅ | Tek CLAUDE.md ile Claude çıktısını kısaltır; token tasarrufu, sıfır kurulum. | Ücretsiz, tek dosya |
| [garethmanning/education-agent-skills](https://github.com/garethmanning/education-agent-skills) | 1147 | ✅ | Kanıta dayalı öğretim/müfredat plugin'i + 165 skill (formatif ölçme, geri çağırma); tekrar sistemi ve soru tasarımı fikri. | Ücretsiz skill |
| [getagentseal/codeburn](https://github.com/getagentseal/codeburn) | 12104 | ✅ | Claude Code token/maliyet kullanımını yerelde izler; hangi iş akışı token yiyor görmek için. | Ücretsiz, yerel (Node) |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60017 | ✅ | Claude Code skill/hook/komut seçkisi; token ve orkestrasyon araçlarını bulmak için dizin. | Liste, ücretsiz |
| [jaypokale/chisle](https://github.com/jaypokale/chisle) | 1362 | ✅ | Kısa yanıt + araç çıktısı sıkıştırma ile Claude Code token faturasını düşürür. | Ücretsiz, plugin/skill |
| [jgravelle/jcodemunch-mcp](https://github.com/jgravelle/jcodemunch-mcp) | 2901 | ✅ | Sembol düzeyinde kod getirme (tüm dosya yerine fonksiyon); bin/*.py'de token tasarrufu. | Kişisel kullanım ücretsiz (çift lisans, ticari ücretli); yerel MCP |
| [mnfst/awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis) | 15266 | ✅ | Kalıcı ücretsiz LLM API listesi (Gemini, Groq, OpenRouter vb.) ve limitleri; hangi sağlayıcıdan soru üretimi/doğrulama çağrısı yapılacağını seçmek için. | Liste; sağlayıcıların ücretsiz anahtarı gerekir, ama Gemini anahtarı zaten var |
| [nejib1/free-llm](https://github.com/nejib1/free-llm) | 1332 | ✅ | 82 ücretsiz LLM sağlayıcı / 470+ model, limitleri, kartsız seçenekler; Gemini kotası dolunca yedek bulmak için. | Liste; bazı sağlayıcılar kayıt ister |
| [open-free-llm-api/awesome-freellm-apis](https://github.com/open-free-llm-api/awesome-freellm-apis) | 6742 | ✅ | 40+ sağlayıcının ücretsiz LLM API'si, limit/bağlam penceresi, makine okunur dizin; ücretsiz yedek model bulmak için. | Liste; sağlayıcı anahtarı gerekir |
| [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) | 30455 | ✅ | Koordinatlı Markdown/JSON çıkarır; yerel mod yalnız dijital (metin katmanlı) PDF içindir, taranmış sayfa için AI hibrit modu gerekir. | Apache-2.0; Java 11+, CPU, yerel mod 0.015 sn/sayfa |
| [piebald-ai/claude-code-system-prompts](https://github.com/piebald-ai/claude-code-system-prompts) | 13328 | ✅ | Claude Code sistem prompt ve araç tanımlarının dökümü; ajanı hatasız yönlendirmeyi öğrenmek için referans. | Ücretsiz, okuma amaçlı |
| [pymupdf/pymupdf](https://github.com/pymupdf/pymupdf) | 11318 | ✅ | Slayt sayfasından bölge kırpma, metin bloğu koordinatı, vurgu/alt çizgi çizme; kırmızı çerçeve+ok SS işi için çekirdek kütüphane. | AGPL/ücretsiz, pip, CPU |
| [raine/anki-llm](https://github.com/raine/anki-llm) | 318 | ✅ | Anki kartlarını LLM ile toplu üretip düzelten CLI/TUI; slayttan Anki/flashcard çıktısı ve dosya tabanlı (gözden geçirilebilir) iş akışı için. | MIT tarzı CLI; Gemini/OpenAI-uyumlu anahtar, AnkiConnect (Anki masaüstü) yoksa dosya modu |
| [studentsuite/awesome-skills-plugins-for-students](https://github.com/studentsuite/awesome-skills-plugins-for-students) | 45 | ✅ | Öğrenciye yönelik Claude Code skill/plugin seçkisi; flashcard/çalışma skill'lerini bulmak için. | Liste, ücretsiz |
| [syuan03/skill-anything](https://github.com/syuan03/skill-anything) | 358 | ✅ | PDF/video/metinden 6 soru tipli quiz + flashcard + çalışma paketi üretir; tek komutla öğrenci çıktısı iskeleti. | MIT, Python 3.10+; LLM anahtarı (Gemini/OpenAI-uyumlu) |
| [voltagent/awesome-claude-code-subagents](https://github.com/voltagent/awesome-claude-code-subagents) | 27259 | ✅ | 100+ hazır subagent; paralel slayt/soru üretim işleri için şablon. | Ücretsiz |
| [voltagent/claude-code-skills](https://github.com/voltagent/claude-code-skills) | 38089 | ✅ | 1000+ skill seçkisi; eğitim/doküman skill'lerini aramak için dizin. | Ücretsiz |
| [zekainie/universal-examprep-skill](https://github.com/zekainie/universal-examprep-skill) | 607 | ✅ | Slayt/çıkmış soruları kaynak alan, "ders notundan kaynak göstererek yanıtla" (halüsinasyon önleyen) sınav hazırlık Claude Code skill'i; kaynak-izlenebilirlik fikri sıfır hata hedefine uygun. | Ücretsiz skill, Claude Code'da çalışır |
| [2362094903-ops/study-assistant-skills](https://github.com/2362094903-ops/study-assistant-skills) | 44 | 🟡 | Ders kitabı/slayttan bölüm bölüm çalışma skill seti (Çince). | Ücretsiz |
| [agmmnn/turkish-nlp-resources](https://github.com/agmmnn/turkish-nlp-resources) | 199 | 🟡 | Türkçe NLP araç/veri seti dizini. | Liste |
| [ahmetaa/zemberek-nlp](https://github.com/ahmetaa/zemberek-nlp) | 1393 | 🟡 | Türkçe morfoloji/NLP (Java); dolaylı: Türkçe ek/kök normalizasyonu, soru-slayt eşleştirmede. | Java gerekir, ücretsiz |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 31272 | 🟡 | 410 skill; çoğu yazılım odaklı, dolaylı. | Ücretsiz |
| [amardeeplakshkar/awesome-free-llm-apis](https://github.com/amardeeplakshkar/awesome-free-llm-apis) | – | 🟡 | Kalıcı ücretsiz katman listesi (mnfst ile örtüşür). | Liste |
| [andychiangsh/cdgp](https://github.com/andychiangsh/cdgp) | 12 | 🟡 | Cloze çeldirici üretimi (EMNLP); İngilizce, fikir kaynağı. | Model indirme |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 49863 | 🟡 | Resmi plugin dizini; skill-creator vb. için referans. | Ücretsiz |
| [anthropics/skills (web)](https://github.com/anthropics/skills (web)) | – | 🟡 | Resmi skill örnekleri; tum.txt'te büyük olasılıkla var, doğrulayın. | Ücretsiz |
| [arifozgun/opengem](https://github.com/arifozgun/opengem) | 55 | 🟡 | Tek dosyalık ücretsiz Gemini/OpenAI/Anthropic-uyumlu geçit; kota paylaşımı. | Gemini anahtarı |
| [assafkip/claudemy](https://github.com/assafkip/claudemy) | 737 | 🟡 | Konudan araştırıp kurs üreten skill; web erişimi kısıtlı ortamda sınırlı. | Ücretsiz |
| [bhala-srinivash/agent-tutor-skill](https://github.com/bhala-srinivash/agent-tutor-skill) | 25 | 🟡 | FSRS aralıklı tekrar + öğretim döngüsü skill'i. | Ücretsiz skill |
| [bio-nlp/medqg (mcqg-srefine)](https://github.com/bio-nlp/medqg (mcqg-srefine)) | ~100 (web) | 🟡 | USMLE MCQ üret→eleştir→düzelt döngüsü; kod OpenAI GPT-3/4 anahtarı (ücretli) ister, Gemini'ye uyarlanmalı; yöntem/prompt şablonu olarak değerli. | Kod açık; OpenAI API (ücretli) |
| [brickfrog/ankigen](https://github.com/brickfrog/ankigen) | 26 | 🟡 | Konudan LLM ile csv/.apkg Anki destesi üretir (Gradio); .apkg çıktısı iPad Anki için uygun. | Ücretsiz; LLM anahtarı |
| [cabbage2000-lab/textbook-writer-skills](https://github.com/cabbage2000-lab/textbook-writer-skills) | 59 | 🟡 | UbD ile ders materyali yazım skill'leri. | Ücretsiz |
| [catchthetornado/text-extract-api](https://github.com/catchthetornado/text-extract-api) | 3196 | 🟡 | OCR+Ollama ile belge çıkarımı API'si; Docker/Ollama gerektirir. | Docker/Ollama |
| [centminmod/my-claude-code-setup](https://github.com/centminmod/my-claude-code-setup) | 2768 | 🟡 | CLAUDE.md "bellek bankası" başlangıç şablonu; mevcut yapıyı iyileştirme fikri. | Ücretsiz |
| [chatdoc-com/ocrflux](https://github.com/chatdoc-com/ocrflux) | 2533 | 🟡 | PDF→Markdown çok-modelli araç; GPU gerekir. | GPU |
| [chatgpt3a01/claude-educational-ai-skills](https://github.com/chatgpt3a01/claude-educational-ai-skills) | 36 | 🟡 | Eğitim teknolojisi AI skill'leri. | Ücretsiz |
| [chats-lab/verbalized-sampling](https://github.com/chats-lab/verbalized-sampling) | 828 | 🟡 | Çeşitlilik için örnekleme prompt stratejisi; çeldirici çeşitliliği için kullanılabilir. | Ücretsiz |
| [cheaper-inference/omniroute](https://github.com/cheaper-inference/omniroute) | 94043 | 🟡 | ~505 sağlayıcı / 76 ücretsiz için OpenAI-uyumlu tek uç nokta; tum.txt'te OmniRoute ailesi zaten var, doğrudan bu fork değerlendirilmeli. | Ücretsiz; sunucu/Node kurulumu, ağ kısıtı yüzünden bu ortamda sınırlı |
| [chen010325/paddleocr-local](https://github.com/chen010325/paddleocr-local) | 147 | 🟡 | PaddleOCR vb. 5 OCR modeli WebUI; ağır model, CPU'da yavaş. | Ücretsiz, model indirme |
| [chrisryugj/kordoc](https://github.com/chrisryugj/kordoc) | 3327 | 🟡 | Kore belgeleri için (HWP/PDF→MD); amaca ters, yalnız PDF kısmı. | Ücretsiz |
| [clawlabsai/free-ai-models](https://github.com/clawlabsai/free-ai-models) | 318 | 🟡 | Günlük güncellenen ücretsiz model sıralaması; keşif listesi. | Liste |
| [cytostack/openwolf](https://github.com/cytostack/openwolf) | 2412 | 🟡 | Claude Code/Codex arası taşınabilir proje belleği + token muhasebesi. | Ücretsiz |
| [dailymed / medevalarena (makale)](https://github.com/dailymed / medevalarena (makale)) | – | 🟡 | LLM-hakem topluluğu ile soru mantık/tıbbi doğruluk denetimi; çoklu model çapraz kontrol fikri. | Kod bulunamadı |
| [datalab-to/marker](https://github.com/datalab-to/marker) | 41263 | 🟡 | PDF→Markdown/JSON; GPL kod + OpenRAIL-M ağırlık (kişisel kullanım serbest). Model ağırlıkları HF/S3'ten iner; bu ortamın ağ listesinde yok, çalışması belirsiz. | Ücretsiz; CPU/GPU; model indirme gerekir |
| [davepoon/buildwithclaude](https://github.com/davepoon/buildwithclaude) | 3864 | 🟡 | Skill/agent/hook merkezi dizin. | Ücretsiz |
| [decolua/9router](https://github.com/decolua/9router) | 33442 | 🟡 | Claude Code'u ücretsiz modellere bağlayan yönlendirici; ağ kısıtı. | Ücretsiz; dış host erişimi gerekir |
| [deusyu/translate-book](https://github.com/deusyu/translate-book) | 2581 | 🟡 | Kitap çevirisi skill'i; İngilizce TUS kaynaklarını Türkçeye çevirmede dolaylı. | LLM kotası |
| [devsujal/mcq-generator](https://github.com/devsujal/mcq-generator) | az | 🟡 | Gemini+LangChain ile PDF'ten MCQ betiği; Gemini anahtarı ile çalışır. | Ücretsiz Gemini anahtarı |
| [diegomarzaa/pdf-ocr-obsidian](https://github.com/diegomarzaa/pdf-ocr-obsidian) | 348 | 🟡 | Mistral OCR ile PDF→MD; Mistral API (ücretsiz katman var, sınırlı). | Mistral anahtarı |
| [dmis-lab/rag2](https://github.com/dmis-lab/rag2) | 41 | 🟡 | Tıbbi soru-cevapta gerekçe-yönlendirmeli RAG; slayttan kaynaklı doğrulama fikri. | Araştırma kodu, GPU/model gerekebilir |
| [dreambigou/eli5](https://github.com/dreambigou/eli5) | 2311 | 🟡 | Açıklama tonunu uyarlayan skill; "Akılda kalsın" metinleri için ilham. | Ücretsiz skill |
| [drmingler/docling-api](https://github.com/drmingler/docling-api) | 1502 | 🟡 | Docling tabanlı dönüştürme API'si; Docker odaklı. | Docker |
| [ecuidev/obsidian-quiz-generator](https://github.com/ecuidev/obsidian-quiz-generator) | 174 | 🟡 | Notlardan flashcard/quiz üretimi (Gemini dahil); Obsidian gerektirir, fikir/prompt kaynağı. | Ücretsiz eklenti; Obsidian |
| [emres/turkish-deasciifier](https://github.com/emres/turkish-deasciifier) | 158 | 🟡 | OCR/ASCII bozulmuş Türkçe metni (ı,ş,ğ) düzeltir; taranmış banka OCR'ı sonrası temizlik. | Ücretsiz, pip |
| [exelite-dev/free-gemini-pro-api](https://github.com/exelite-dev/free-gemini-pro-api) | 60 | 🟡 | Gemini web proxy (OpenAI/Anthropic uyumlu); ToS riskli, ücretsiz Gemini anahtarı varken gereksiz. | Çerez/oturum gerekir |
| [farion1231/cc-switch](https://github.com/farion1231/cc-switch) | 161205 | 🟡 | Claude Code/Codex sağlayıcı değiştirici masaüstü uygulaması; iPad/bulutta işe yaramaz. | Masaüstü uygulaması |
| [firecrawl/anydoc](https://github.com/firecrawl/anydoc) | 23975 | 🟡 | Word/PPT/PDF→Markdown (Rust+Node); pptx slayt kaynağı için hızlı çıkarım. | Ücretsiz, binary |
| [flysheep-ai/education-skills](https://github.com/flysheep-ai/education-skills) | 136 | 🟡 | Eğitim Claude Code skill koleksiyonu (Çince). | Ücretsiz |
| [fureys52-oss/ankreator](https://github.com/fureys52-oss/ankreator) | 15 | 🟡 | PDF'ten görselli Anki destesi; slayt görselli kart fikri. | Ücretsiz, küçük proje, kalite belirsiz |
| [fzampirolli/mctest](https://github.com/fzampirolli/mctest) | 9 | 🟡 | Bireyselleştirilmiş sınav üretici/okuyucu + LLM geri bildirimi; sınav PDF'i fikri. | Ücretsiz; LaTeX gerekebilir |
| [ganlak/mcqgenerator](https://github.com/ganlak/mcqgenerator) | az | 🟡 | PDF'ten LangChain ile MCQ üretip CSV'ye döker; sıfır-hata kontrolü yok, yalnız iskelet. | Ücretsiz; OpenAI/Gemini anahtarı |
| [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) | 3805 | 🟡 | Spec-öncelikli uzun iş akışları; soru üretim spec'i için yapı. | Ücretsiz |
| [guicortei/feynman-technique](https://github.com/guicortei/feynman-technique) | 54 | 🟡 | Mekanizma-önce Feynman açıklama skill'i; açıklama yazım stili. | Ücretsiz |
| [helixnow/deep-student](https://github.com/helixnow/deep-student) | 503 | 🟡 | Yerel-öncelikli yapay zekâ öğrenme çalışma tezgâhı; masaüstü uygulaması. | Ücretsiz; masaüstü kurulum |
| [horilla/claudectx](https://github.com/horilla/claudectx) | ~? | 🟡 | Claude Code token kullanımını yüzde 80'e kadar azalttığını iddia eden npm/brew aracı (web); iddia doğrulanmadı. | MIT, npm |
| [houseofmvps/codesight](https://github.com/houseofmvps/codesight) | 1438 | 🟡 | Web framework/ORM algılayıp proje bağlam özeti çıkarır (npx); bin/*.py Python betikleri için kazancı sınırlı. | Ücretsiz, npx |
| [humphreysun98/smart-study-agent](https://github.com/humphreysun98/smart-study-agent) | 59 | 🟡 | FSRS ile tekrar zamanlaması yapan çalışma ajanı; tekrar sistemi için FSRS fikri. | Ücretsiz; LLM anahtarı |
| [ibrahimqureshae/mdflux](https://github.com/ibrahimqureshae/mdflux) | 600 | 🟡 | Taranmış PDF'i Markdown'a çeviren masaüstü uygulama; bulutta uygun değil. | Masaüstü GUI |
| [jakeschincariol/arena-skill](https://github.com/jakeschincariol/arena-skill) | 1755 | 🟡 | Aynı görevin 100 varyantını yarıştırıp en iyisini seçer; soru kalitesi seçimi fikri, token pahalı. | Ücretsiz skill; çok token |
| [jasperket/clanki](https://github.com/jasperket/clanki) | 45 | 🟡 | Anki için MCP sunucusu; yerel Anki gerekir. | AnkiConnect |
| [jessicalundin/graph_testing_harness](https://github.com/jessicalundin/graph_testing_harness) | az | 🟡 | Kılavuz grafiğinden dinamik tıbbi MCQ üretimi (arXiv 2508.20810); yöntem fikri. | Araştırma kodu |
| [justlovemaki/aiclient2api](https://github.com/justlovemaki/aiclient2api) | 9053 | 🟡 | Çok protokollü AI API proxy; hesap/oturum gerektirir. | Çeşitli hesaplar |
| [k-dense-ai/scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) | 60541 | 🟡 | Bilimsel skill kütüphanesi (biyoloji/tıp literatür dahil); dolaylı, tıbbi bilgi kaynağı olarak slayt dışı bilgi riski. | Ücretsiz |
| [keli-wen/agy-staff](https://github.com/keli-wen/agy-staff) | 971 | 🟡 | Gemini CLI (agy)'yi Claude Code'a hızlı yardımcı ajan yapar; Gemini erişimi şart. | Google girişi |
| [li-evan/bloomtutor](https://github.com/li-evan/bloomtutor) | 371 | 🟡 | Bloom taksonomisi tabanlı uyarlanır tutor skill'i; soru zorluk seviyesi fikri. | Ücretsiz |
| [llmsresearch/llm-flashcards](https://github.com/llmsresearch/llm-flashcards) | 148 | 🟡 | LLM konulu hazır flashcard; içerik uygun değil, yalnız tasarım ilhamı. | Ücretsiz |
| [lowwwbank/anything-to-course](https://github.com/lowwwbank/anything-to-course) | 47 | 🟡 | Materyali öğrenme bilimine dayalı kendi kendine kursa dönüştüren skill. | Ücretsiz skill |
| [makeit-run/learn-anything](https://github.com/makeit-run/learn-anything) | 9 | 🟡 | Konudan quiz+çalışma web uygulaması üreten skill. | Ücretsiz |
| [markpdfdown/markpdfdown](https://github.com/markpdfdown/markpdfdown) | 2337 | 🟡 | Vision-LLM tabanlı PDF→Markdown; Gemini ile kullanılabilir. | Vision API anahtarı |
| [mufeedvh/code2prompt](https://github.com/mufeedvh/code2prompt) | 7784 | 🟡 | Kod tabanını tek prompt'a çevirir, token sayar; bağlamı şişirdiği için Claude Code token tasarrufuna değil, harici LLM'e kod vermeye yarar. | Rust CLI, ücretsiz |
| [mvalentsev/awesome-free-ai-coding](https://github.com/mvalentsev/awesome-free-ai-coding) | 336 | 🟡 | İki haftada bir doğrulanan yasal ücretsiz LLM API/kod ajanı listesi. | Liste |
| [nailuogg/anki-mcp-server](https://github.com/nailuogg/anki-mcp-server) | 259 | 🟡 | Anki'yi MCP ile Claude'a bağlar; Anki masaüstü şart, bu ortamda çalışmaz. | AnkiConnect gerekir |
| [nanonets/docstrange](https://github.com/nanonets/docstrange) | 1593 | 🟡 | Belgeyi Markdown/JSON'a çevirir; bulut API'ye yaslanabilir. | Kısmen ücretli bulut |
| [natively-ai-assistant/natively-cluely-ai-assistant](https://github.com/natively-ai-assistant/natively-cluely-ai-assistant) | 3528 | 🟡 | Not alma/toplantı asistanı; ders kaydı notu için masaüstü, dolaylı. | Masaüstü |
| [ndpvt-web/deeptutor-claude-skill](https://github.com/ndpvt-web/deeptutor-claude-skill) | 52 | 🟡 | Grafik-destekli RAG öğretim skill'i. | Ücretsiz |
| [nebutra/mineru-skill](https://github.com/nebutra/mineru-skill) | 142 | 🟡 | MinerU'yu Claude skill olarak sarar; MinerU gereksinimleri geçerli. | Ücretsiz |
| [nettee/gemini-cli-proxy](https://github.com/nettee/gemini-cli-proxy) | 150 | 🟡 | Gemini CLI'yi OpenAI-uyumlu API yapar; Gemini CLI oturumu gerekir. | Google girişi |
| [nicobailon/pi-mcp-adapter](https://github.com/nicobailon/pi-mcp-adapter) | 1674 | 🟡 | Token-verimli MCP adaptörü ama Pi ajanı içindir, Claude Code değil. | Ücretsiz |
| [obulat/zeyrek](https://github.com/obulat/zeyrek) | 72 | 🟡 | Python Türkçe morfolojik çözümleyici (Zemberek portu); soru bankasını slayt konularıyla eşleştirirken kök bulma. | Ücretsiz, pip, CPU |
| [oomol-lab/pdf-craft](https://github.com/oomol-lab/pdf-craft) | 6901 | 🟡 | Taranmış kitap PDF'lerini dönüştürür; OCR modeli (GPU tercih), disk ağır. | Ücretsiz; model indirme |
| [opendatalab/mineru](https://github.com/opendatalab/mineru) | 85196 | 🟡 | Karmaşık PDF→Markdown/JSON, OCR; modelleri HuggingFace/ModelScope'tan indirir, bu ortamda ağ kapalı; CPU çok yavaş. | Ücretsiz; model indirme |
| [otuncelli/turkish-stemmer-python](https://github.com/otuncelli/turkish-stemmer-python) | 232 | 🟡 | Hafif Türkçe kök bulucu; Jaccard eşleştirmeyi iyileştirebilir. | Ücretsiz, pip |
| [outerspacee/free-ai-apis](https://github.com/outerspacee/free-ai-apis) | 583 | 🟡 | Kartsız 100+ ücretsiz AI API listesi. | Liste |
| [paritok-official/paritok-4b-v1](https://github.com/paritok-official/paritok-4b-v1) | 1418 | 🟡 | Ajan token sıkıştırma ağ geçidi; 4B model, GPU/ağ gerekebilir. | Model barındırma |
| [paulcreusy/mcqmaker](https://github.com/paulcreusy/mcqmaker) | az | 🟡 | PDF'ten MCQ üretici; küçük proje. | Ücretsiz |
| [polaris-aeterna/loom-notes](https://github.com/polaris-aeterna/loom-notes) | 181 | 🟡 | Boşluk doldurmalı çalışma notları için XeLaTeX sınıfı + skill; çıktı biçimi ilham verir. | Ücretsiz; LaTeX (TeX Live) kurulumu gerekir, disk ağır |
| [pragativerma18/mlh-quizzet](https://github.com/pragativerma18/mlh-quizzet) | 97 | 🟡 | Yüklenen PDF/metinden quiz üretir; basit, kalite kontrol yok. | Ücretsiz; LLM anahtarı |
| [promtengineer/anki_flashcard_generator](https://github.com/promtengineer/anki_flashcard_generator) | 188 | 🟡 | PDF'ten LLM ile Anki kartı; eski (2023), ChatGPT'ye bağlı, prompt fikri. | OpenAI anahtarı (ücretli) uyarlanmalı |
| [rapidai/rapiddoc](https://github.com/rapidai/rapiddoc) | 263 | 🟡 | Hızlı PDF veri çıkarımı (ONNX, CPU dostu); taranmış TR için doğruluk belirsiz. | Ücretsiz, CPU |
| [shinpr/claude-code-workflows](https://github.com/shinpr/claude-code-workflows) | 726 | 🟡 | Planlı odaklı iş akışları; orkestrasyon fikri. | Ücretsiz |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 51493 | 🟡 | 3000+ skill dizini; arama için, tum.txt'teki seçkilerle örtüşür. | Ücretsiz |
| [sylphxai/anymd](https://github.com/sylphxai/anymd) | 1098 | 🟡 | PDF/Word/PPT/görsel(OCR)→Markdown; pptx slaytları metne çevirmek için. | Ücretsiz |
| [teamchong/pxpipe](https://github.com/teamchong/pxpipe) | 8074 | 🟡 | Metin bağlamını görsel olarak vererek token düşürür; deneysel, güvenilirlik riski sıfır hata hedefinde. | Ücretsiz; deneysel |
| [thiswillbeyourgithub/ankiaiutils](https://github.com/thiswillbeyourgithub/ankiaiutils) | 900 | 🟡 | Anki kartlarına LLM ile açıklama/anımsatıcı/görsel ekler; Anki masaüstü gerekir. | Ücretsiz; Anki + API anahtarı |
| [tovtechorg/tov-learn](https://github.com/tovtechorg/tov-learn) | 37 | 🟡 | Aralıklı tekrarlı etkileşimli tutor skill'i. | Ücretsiz skill |
| [turkish-nlp-suite/turkish-spacy-models](https://github.com/turkish-nlp-suite/turkish-spacy-models) | 93 | 🟡 | Türkçe spaCy modelleri; tıbbi metinde sınırlı. | Ücretsiz, HF'den indirme |
| [uhm-j/dailymed](https://github.com/uhm-j/dailymed) | az | 🟡 | Yalnız quiz üretim prompt'ları (boru hattı kodu yok); doğrulama/zorluk adımı fikri için okunur. | Prompt dosyaları |
| [umass-ml4ed/prompt_distractor_generation_naacl](https://github.com/umass-ml4ed/prompt_distractor_generation_naacl) | 9 | 🟡 | LLM ile çeldirici üretimi prompt çalışması; prompt şablonları için. | LLM API |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 88991 | 🟡 | Web kazıma; ağ kısıtlı ortamda sınırlı, dolaylı. | Cloud ücretli kısım var |
| [vanderbilt-data-science/knowledge-spaces](https://github.com/vanderbilt-data-science/knowledge-spaces) | 38 | 🟡 | Bilgi Uzayı Kuramı ile uyarlanır ölçme için 10 skill. | Ücretsiz |
| [vngrs-ai/vnlp](https://github.com/vngrs-ai/vnlp) | 291 | 🟡 | Türkçe NLP araçları (lemmatizer, NER); eşleştirme ön işlemesi, model indirir. | Ücretsiz; TF/model |
| [voidful/bdg](https://github.com/voidful/bdg) | 27 | 🟡 | BERT tabanlı çeldirici üretimi; GPU/model gerekir, Türkçe değil. | GPU |
| [vorojar/folio-ocr](https://github.com/vorojar/folio-ocr) | 487 | 🟡 | Ollama+GLM-OCR toplu OCR; yerel LLM/GPU gerekir. | Ollama/GPU |
| [yifan-gao/distractor-generation-race](https://github.com/yifan-gao/distractor-generation-race) | 70 | 🟡 | Çeldirici üretimi araştırma kodu (2019); GPU/eski model, yalnız fikir. | GPU önerilir |
| [yigitkonur/api-llm-ocr](https://github.com/yigitkonur/api-llm-ocr) | 901 | 🟡 | Vision LLM ile PDF→Markdown; Gemini vision ile çalışabilir ama API maliyeti/kota. | LLM vision anahtarı |
| [zebbern/no-cost-ai](https://github.com/zebbern/no-cost-ai) | 2487 | 🟡 | 80+ ücretsiz AI servisi; kalitesi karışık. | Liste |

## ❌ Yaramaz (ilgisiz)

| Repo | Neden |
|---|---|
| 0xnyk/council-of-high-intelligence | 18 AI personayla karar tartıştırıyor; soru üretimi/slayt işine doğrudan katkısı yok. |
| 0xs4n4tg/papercut-explainer | Kağıt kolaj dikey video üretiyor; hedeflerle ilgisiz. |
| a2ui-project/a2ui | Agent'lar için generative UI çerçevesi; PDF soru bankasına katkısı yok. |
| abhinavxd/libredesk | Müşteri destek gelen kutusu; ilgisiz. |
| addyosmani/web-quality-skills | Web performans/Lighthouse skill'leri; PDF/soru işinde gereksiz. |
| ag-ui-protocol/ag-ui | Agent-UI olay protokolü; ilgisiz. |
| agent-substrate/substrate | Kubernetes üzerinde agent runtime; kullanıcı ortamında çalışmaz. |
| agentes-chat/agentes-chat | Ekip sohbeti; ilgisiz. |
| agentverse-os/agentverse-os | Kişisel bulut OS; Docker ister, ilgisiz. |
| agentvivekkumar/dontbemichael | Küçük işletme AI ofisi masaüstü uygulaması; ilgisiz. |
| ahmedkhaleel2004/gitdiagram | Repo mimarisi diyagramı; hedeflerle ilgisiz. |
| ahujasid/mcp-for-blender | Blender MCP; ilgisiz. |
| ai-on-gke/substrate-gke | GKE'ye Substrate kurar, faturalı GCP kaynağı oluşturur; ilgisiz. |
| airbnb/lottie-web | Web animasyon kütüphanesi; ilgisiz. |
| alesha-pro/llm.asm | RTX 30xx GPU'da assembly AI OS; GPU yok, ilgisiz. |
| alexsjones/llmfit | Donanıma uygun yerel LLM seçer; GPU yok, bulutta yararsız. |
| altic-dev/fluidvoice | Mac dikte uygulaması; iPad'de/bulutta kullanılamaz. |
| andrewyng/openworker | Masaüstü AI iş arkadaşı (macOS/Windows); iPad ve bulut ortamında çalışmaz. |
| anil-matcha/open-generative-ai | AI görüntü/video üretim stüdyosu; ders sorusuyla ilgisiz ve muapi API ister. |
| animate-css/animate.css | CSS animasyonları; ilgisiz. |
| anmolsaini16/mapcn | React harita bileşenleri; ilgisiz. |
| anomalyco/hex | Yerel sesle yazma uygulaması; iPad'de kullanılamaz. |
| anthropics/claude-code | Claude Code'un kendi deposu; zaten kullanılıyor, ek katkı yok. |
| anthropics/claude-for-legal | Avukatlara yönelik eklentiler; ilgisiz. |
| anthropics/formal-math | Lean 4 matematik ispatları; ilgisiz. |
| apify/apify-mcp-server | Web scraping MCP'si; ücretli platform, ilgisiz. |
| appflowy-io/appflowy | Notion alternatifi not uygulaması; hedef dışı. |
| appwrite/appwrite | Backend platformu; ilgisiz. |
| archtechx/tenancy | Laravel multi-tenancy; ilgisiz. |
| ardia-browser/ardia | Mac tarayıcısı; ilgisiz. |
| arnasdon/wacrm | WhatsApp CRM; ilgisiz. |
| athemeroy/awesome-claude-5-5-videos | Claude ile video yapma örnek listesi; hedef dışı. |
| augani/openreel-video | Tarayıcı video editörü; ilgisiz. |
| avelino/awesome-go | Go kaynak listesi; ilgisiz. |
| aws/aws-emulator | AWS yerel emülatörü; ilgisiz. |
| baarai/artex | Sızma testi platformu; ilgisiz. |
| basecamp/omarchy | Arch Linux dağıtımı; ilgisiz. |
| benchup3d/benchup | Ahşap 3D modelleme; ilgisiz. |
| bex-co/bex | Deploy platformu; ilgisiz. |
| bilawalsidhu/gods-eye-view | Tarayıcıda uydu simülatörü; ilgisiz. |
| bitcoin-core/gui | Bitcoin Core arayüzü; ilgisiz. |
| bitcoin/bitcoin | Bitcoin Core; ilgisiz. |
| bittersecurity/decepticon | Otonom red team agent; ilgisiz. |
| blender/blender | 3D yazılımı; ilgisiz. |
| bookorbit/bookorbit | Kitap kütüphanesi sunucusu; ilgisiz. |
| bradautomates/claude-video | Ajana video izletir; ders slaytı PDF olduğundan gereksiz. |
| browser-use/browser-use | Tarayıcı otomasyon ajanı; ağ erişimi kısıtlı ortamda işe yaramaz. |
| charlie947/social-media-skills | LinkedIn/Reel sosyal medya becerileri; tıp soru bankasıyla ilgisiz. |
| chartjs/chart.js | Grafik kütüphanesi; ilgisiz. |
| chatwoot/chatwoot | Destek masası; ilgisiz. |
| chromedevtools/chrome-devtools-mcp | Chrome'u ajanla kontrol; ağ kısıtlı, ilgisiz. |
| clipy-recorder/clipy | Ekran kaydedici; ilgisiz. |
| cloakhq/cloakbrowser | Bot tespitini aşan Chromium; ilgisiz ve etik sorunlu. |
| cloudflare/security-audit-skill | Güvenlik denetim skill'i; ilgisiz. |
| codecrafters-io/build-your-own-x | Sıfırdan yapma öğreticileri; ilgisiz. |
| comfy-org/comfyui | Görsel/video üretim iş akışı; GPU ister. |
| composiohq/awesome-codex-skills | Codex'e özel skill listesi; Claude Code için dolaylı. |
| coollabsio/coolify | Self-hosted deploy; ilgisiz. |
| copilotkit/openbot | AI çalışma alanı uygulaması; ilgisiz. |
| corebunch/instatic | Web sitesi editörü; ilgisiz. |
| coreyhaines31/marketingskills | Pazarlama skill'leri; ilgisiz. |
| crmne/zapfast | WhatsApp masaüstü; ilgisiz. |
| croffasia/itsaplan | Issue tracker; ilgisiz. |
| cundaai/kurulum | Türkçe repo kurulum belgeleri (README okundu); doğrudan araç değil. |
| cursor/plugins | Cursor eklenti deposu; Claude Code'a uymaz. |
| d3/d3 | Veri görselleştirme; ilgisiz. |
| d4vinci/scrapling | Web scraping; ağ kısıtlı, ilgisiz. |
| datazip-inc/olake-fusion | Veri gölü/Iceberg aracı; ilgisiz. |
| datazip-inc/olake-go | Veri aktarım motoru; ilgisiz. |
| datazip-inc/olake-ui | OLake veri hattı arayüzü; ilgisiz. |
| davidhdev/react-bits | React animasyon bileşenleri; ilgisiz. |
| deanchensj/jiangshan-map | Çin tarih atlası; ilgisiz. |
| debpalash/voicestudio | Ses klonlama/dikte; GPU/yerel model ister. |
| dji-sdk/robomaster-sdk | DJI robot SDK; ilgisiz. |
| dmtrkovalenko/fframes | Rust ile video render; ilgisiz. |
| docker/compose | Docker aracı; ortamda Docker yok. |
| docusealco/docuseal | İmza platformu; ilgisiz. |
| dokploy/dokploy | Self-hosted deploy; ilgisiz. |
| donchitos/claude-code-game-studios | Oyun stüdyosu şablonu; ilgisiz. |
| dream-num/univer | Gömülebilir Office SDK; ilgisiz. |
| duartesantos8/opengym | Antrenman takipçisi; ilgisiz. |
| duongductrong/snapzy | Mac ekran görüntüsü; iPad'de yok. |
| dwmkerr/hacker-laws | Yazılım yasaları rehberi; ilgisiz. |
| earthtojake/text-to-cad | Yazıdan CAD; ilgisiz. |
| egoist/mygo | Go masaüstü uygulama çatısı; ilgisiz. |
| elastic/elasticsearch | Elasticsearch dokümantasyon rehberi; ilgisiz. |
| elementalsouls/claude-bughunter | Bug bounty skill'leri; ilgisiz. |
| elvarofficial/teardown | Makine 3D simülatörü üretimi; ilgisiz. |
| erkamyaman/rust-anything | Rust'a taşıma davranış karşılaştırma CLI'ı; ilgisiz. |
| ersinkoc/phonebox | Eski telefonu masaüstü paneline çevirir; soru bankası/Claude hedefleriyle ilgisiz. |
| ethanplusai/sellbird | Satış/e-posta aracı, ilgisiz. |
| every-app/open-seo | SEO aracı, ilgisiz. |
| facebookresearch/neuroai | Beyin/yapay zeka araştırma paketleri; ilgisiz (nörobilim sorusu üretmez). |
| facebookresearch/sam-3d-objects | 3D nesne segmentasyonu, ilgisiz. |
| facebookresearch/universal-brain | EEG/fMRI temel modeli, ilgisiz. |
| fastlane/fastlane | Mobil build/yayın otomasyonu, ilgisiz. |
| filamentphp/filament | Laravel admin paneli, ilgisiz. |
| finos/perspective | Veri tablosu/grafik bileşeni; ilgisiz. |
| flashml-org/freevideo | GPU'lu video üretimi, ilgisiz. |
| flectar/mail | E-posta istemcisi, ilgisiz. |
| floci-io/floci | Yerel AWS emülatörü, ilgisiz. |
| floci-io/floci-cli | Yerel bulut emülatörü CLI; ilgisiz. |
| florinpop17/app-ideas | Uygulama fikirleri listesi, ilgisiz. |
| flutter-cavalry/saf_stream | Android SAF Flutter paketi; ilgisiz. |
| fluxcd/flux2 | Kubernetes GitOps, ilgisiz. |
| forcedotcom/sf-skills | Salesforce skill'leri, ilgisiz. |
| forem/forem | Topluluk platformu, ilgisiz. |
| frigadehq/yogurt | Toplantı kaydı/özeti masaüstü uygulaması; kullanıcı iPad'de, derslerde dolaylı. |
| gelenmedya/rustyfiles | Windows/macOS dosya yöneticisi, ilgisiz. |
| gelenmedya/scoop-rustyfiles | Windows dosya yöneticisi paketi; ilgisiz. |
| georgexie2333/usque-app | WARP VPN istemcisi, ilgisiz. |
| getarcaneapp/arcane | Docker yönetim arayüzü, ilgisiz. |
| gethopp/hopp | Ekran paylaşımı, ilgisiz. |
| gitroomhq/postiz-app | Sosyal medya planlayıcı, ilgisiz. |
| goblinmine/homelab-diagram | Ağ şeması editörü, ilgisiz. |
| godotengine/godot | Oyun motoru, ilgisiz. |
| goharbor/harbor | Container registry, ilgisiz. |
| goharbor/harbor-helm | Harbor Helm chart; ilgisiz. |
| google-deepmind/mujoco | Fizik simülatörü, ilgisiz. |
| google-labs-code/stitch-skills | Stitch tasarım→kod skill'leri, ilgisiz. |
| google-research/paper-orchestra | Akademik makale yazma ajanı, ilgisiz. |
| google/anneal | Rust formal doğrulama, ilgisiz. |
| google/artemis | Android'i AI ile kullanma, ilgisiz. |
| google/osv-scanner | Bağımlılık güvenlik tarayıcısı, ilgisiz. |
| googlechrome/modern-web-guidance-src | Aynı skill setinin kaynağı, ilgisiz. |
| gopeedlab/browser-extension | İndirme yöneticisi eklentisi; ilgisiz. |
| gopeedlab/gopeed | İndirme yöneticisi, ilgisiz. |
| grafana/grafana | İzleme panosu, ilgisiz. |
| grafana/loki | Log sistemi, ilgisiz. |
| grapedjuice/ytm-rs | YouTube Music istemcisi, ilgisiz. |
| greensock/gsap | Web animasyon kütüphanesi, ilgisiz. |
| harry0703/moneyprinterturbo | Kısa video üretimi, hedeflerle ilgisiz (zaten kütüphanede). |
| haziqahmedqasmi/peakcut | Video klip üretimi, ilgisiz. |
| heartmula/heartlib | Müzik üretim modeli, ilgisiz. |
| helm/helm | Kubernetes paket yöneticisi, ilgisiz. |
| heygen-com/hyperframes | HTML'den video, ilgisiz. |
| hieunc229/mailflare | Workspace alternatifi, ilgisiz. |
| homeassistant-ai/ha-mcp | Home Assistant MCP, ilgisiz. |
| iamlukethedev/claw3d | Ajanları 3D ofiste izleme, ilgisiz. |
| immich-app/immich | Fotoğraf yedekleme, ilgisiz. |
| infisical/infisical | Sır yönetim platformu; ilgisiz. |
| inlitx/gymmane | Spor kaydı uygulaması, ilgisiz. |
| insane0777/awwwards-mcp | Tasarım referansı MCP, ilgisiz. |
| inukaasith/twindesk | Cihazlar arası paylaşım, ilgisiz. |
| jackwener/opencli | Web sitelerini CLI'a çevirir, tarayıcı gerektirir; ilgisiz. |
| jakeschincariol/console-skill | PS2 oyun portlama skill'i, ilgisiz. |
| jakeschincariol/founder-skill | Girişimci/iş fikri becerileri; ilgisiz. |
| jakeschincariol/instagram-agent-skill | Instagram hesap becerileri; ilgisiz. |
| jakeschincariol/youtube-agent-skill | YouTube kanal becerileri; ilgisiz. |
| jamiepine/voicebox | Ses stüdyosu, ilgisiz. |
| jellyfin/jellyfin | Medya sunucusu, ilgisiz. |
| jellyfin/jellyfin-ffmpeg | Jellyfin için FFmpeg çatalı; ilgisiz. |
| jellyfin/jellyfin-web | Jellyfin web arayüzü; ilgisiz. |
| jesdga95/basalt | Blackwell GPU gerektiren inference, ilgisiz. |
| jingyaogong/minimind | Küçük LM eğitimi öğretisi, GPU gerekir; ilgisiz. |
| joeseesun/opus-video-prompts | Kodla video üretim prompt'ları; hedef dışı. |
| johnheibel/claudeanimationbase | Karakter animasyon başlangıç kiti; ilgisiz. |
| johnheibel/pdoomvideo | Müzik videosu kaynak kodu; ilgisiz. |
| juliangarnier/anime | Animasyon kütüphanesi, ilgisiz. |
| jundot/omlx | Apple Silicon LLM sunucusu, ilgisiz. |
| juspay/hyperswitch | Ödeme altyapısı, ilgisiz. |
| kajisho5/ffmpeg-skill | FFmpeg video kurgu skill'i, ilgisiz. |
| kanaries/graphic-walker | Görsel analiz bileşeni, ilgisiz. |
| kanaries/gw-dsl-parser | Graphic Walker DSL'ini SQL'e çevirir; ilgisiz. |
| kip-dili/kip | Türkçe programlama dili, soru bankasıyla ilgisiz. |
| knifelemon/filee | Masaüstü dosya dönüştürücü, iPad'de çalışmaz. |
| koala73/worldmonitor | Dünya haritası panosu, ilgisiz. |
| krillinai/opencreator | Video çeviri/dublaj, ilgisiz. |
| kronop/vibe-aso | App Store optimizasyonu, ilgisiz. |
| kunkundi/crossdesk | Uzak masaüstü uygulaması; ilgisiz. |
| langbot-app/langbot | Mesajlaşma botu platformu, ilgisiz. |
| langbot-app/langbot-cli | LangBot sohbet botu CLI; ilgisiz. |
| laravel/rust | Rust web framework şablonu, ilgisiz. |
| leanprover/comparator | Lean ispat doğrulayıcı; tıp içeriğiyle ilgisiz. |
| lemomo-ai/lemo-opuscar | Kodla film stilleri; ilgisiz. |
| leonxlnx/taste-skill | Şirket sitesi tasarım skill'i; kullanıcı hedefine katkısı yok. |
| libracoder/kiri | Rust container runtime; Docker gerektiren işleri çözmez, hedefle ilgisiz. |
| lightpanda-io/browser | AI agent için hafif headless browser; soru üretimine katkısı yok. |
| localsend/localsend | Yerel ağda dosya aktarımı; bulut container'da işe yaramaz. |
| localsend/protocol | LocalSend dosya aktarım protokolü; ilgisiz. |
| louis-e/arnis | Haritadan Minecraft dünyası; ilgisiz. |
| louislam/uptime-kuma | Servis izleme aracı; ilgisiz. |
| lukasz-madon/awesome-remote-job | Uzaktan iş listesi; ilgisiz. |
| lumtekvn/lumreels | Metinden dikey video; soru bankası hedefine katkı yok. |
| magicuidesign/magicui | React animasyonlu UI bileşenleri; ilgisiz. |
| magpie-community/plugins | Magpie/OpenCode sağlayıcı eklentileri (abonelik gerektirir); ilgisiz. |
| majidmanzarpour/threejs-game-skills | 3D oyun skill paketi; ilgisiz. |
| makeplane/plane | Jira alternatifi proje yönetimi; ilgisiz. |
| malisper/pgrust | Rust Postgres; ilgisiz. |
| marclou/mailcheap | Bülten uygulaması; ilgisiz. |
| meta/astryx | React design system; ilgisiz. |
| mexicat/pdoom-video | Müzik videosu; ilgisiz. |
| microsoft/vcpkg | C/C++ paket yöneticisi; ilgisiz. |
| microsoft/winget-pkgs | Windows paket deposu; ilgisiz. |
| milind-soni/openmausbot | CLI agent'ları sohbet botuna çevirir; ilgisiz. |
| minimax-ai/minimax-code | MiniMax hesaplı kod agent'ı; ilgisiz. |
| mjmirza/app-store-compliance | App Store red kontrol listesi; ilgisiz. |
| motiondivision/motion | Web animasyon kütüphanesi; ilgisiz. |
| mrdoob/three.js | 3D web kütüphanesi; ilgisiz. |
| mromidev/claude-animated-shorts | Animasyonlu short videosu skill'i; ilgisiz. |
| mxhm11cr/wsm | Sanal macOS pencere aracı; ilgisiz. |
| n8n-io/nod | Kişisel iş agent'ı; ilgisiz. |
| nats-io/nats-server | Mesajlaşma sunucusu; ilgisiz. |
| ndolestudio/httpsms | Android SMS gateway; ilgisiz. |
| nextcloud/server | Bulut dosya sunucusu; ilgisiz. |
| nextlevelbuilder/ui-ux-pro-max-skill | Arayüz design system skill'i; ilgisiz. |
| nexu-io/open-design | Claude Design alternatifi stüdyo; ilgisiz. |
| nexu-io/opengame | Oyun stüdyosu; ilgisiz. |
| nginx/nginx | Web sunucusu; ilgisiz. |
| nilbuild/developer-roadmap | Yazılım yol haritaları; ilgisiz. |
| nocodb/nocodb | Airtable alternatifi; ilgisiz. |
| nodejs/node | Node.js çalışma zamanı; zaten ortamda, ek katkı yok. |
| nutlope/hallmark | Web tasarım skill'i; ilgisiz. |
| nvidia/auto-ontology | Kurumsal text-to-SQL ontoloji; ilgisiz. |
| nvidia/auto-ontology-eval | Text-to-SQL ontoloji değerlendirmesi; ilgisiz. |
| nvlabs/nanolize | Repoyu küçültüp yeniden yazar; ilgisiz. |
| nyllon-software/signudoc | E-imza uygulaması; ilgisiz. |
| octopusreview/octopus | PR inceleme aracı; ilgisiz. |
| onyx-dot-app/onyx | Kurumsal arama platformu; ilgisiz. |
| openai/codex-security | Güvenlik açığı tarayıcı; ilgisiz. |
| openai/whisper | Konuşmadan metne; ders slaytı odaklı hedefte yok (ders kaydı yoksa), GPU. |
| openbmb/minicpm-v-apps | Telefonda MiniCPM-V demosu; ilgisiz. |
| openclaw/openclaw | Sohbet kanallı kişisel asistan; ilgisiz. |
| opencut-app/opencut | Video editörü; ilgisiz. |
| openreplay/openreplay | Oturum kaydı; ilgisiz. |
| opensandbox-group/opensandbox | Agent sandbox altyapısı; Docker gerekir. |
| openvinotoolkit/openvino | Model optimizasyon araç takımı; ilgisiz. |
| openwhispr/openwhispr | Masaüstü dikte uygulaması; iPad/bulut için ilgisiz. |
| org/project | Silinmiş/erişilemedi (README ve repo bulunamadı). |
| oxc-project/tsrs | TypeScript derleyici; ilgisiz. |
| oxidezap/whatsapp-rust | WhatsApp Web Rust kütüphanesi; ilgisiz. |
| palmier-io/palmier-pro | Mac video editörü; ilgisiz. |
| pascalorg/editor | 3D mimari editör; ilgisiz. |
| payloadcms/payload | CMS; ilgisiz. |
| perspective-dev/perspective | Veri tablosu/grafik bileşeni; ilgisiz. |
| phaserjs/phaser | HTML5 oyun çatısı; ilgisiz. |
| phone-harness/phone-harness | Ajanlara telefon kontrolü; bulut hizmeti, ilgisiz. |
| pingdotgg/t3code | Coding agent kontrol arayüzü; masaüstü, ilgisiz. |
| pixijs/pixijs | 2D web grafik; ilgisiz. |
| pookjw/hermesenabler | Apple Watch sideload aracı; ilgisiz. |
| prettier/prettier | Kod biçimlendirici; ilgisiz. |
| prometheus/prometheus | İzleme sistemi; ilgisiz. |
| puckeditor/puck | Sayfa oluşturucu; ilgisiz. |
| qwinkletee/fastsh | Windows shell programı; ilgisiz. |
| rancher/rancher | Kubernetes yönetimi; soru bankası/Claude hedeflerine katkısı yok. |
| ray-lea/argus | Windows görev yöneticisi; ilgisiz. |
| recharts/recharts | React grafik kütüphanesi; ilgisiz. |
| remotion-dev/remotion | React ile video üretimi; ilgisiz. |
| renhuai123/ziwei-doushu | Çin astroloji (Zi Wei) motoru; ilgisiz. |
| resemble-ai/chatterbox | Ses üretimi (TTS); hedefte yok, GPU ister. |
| roboflow/supervision | Nesne tespiti görsel araçları; ilgisiz. |
| rohitg00/ai-engineering-from-scratch | YZ mühendisliği kursu; doğrudan katkı yok. |
| routinemiku/apkstart | Windows'ta APK çalıştırma; ilgisiz. |
| runanywhereai/trnrt | AWS Trainium inference; ilgisiz. |
| rustdesk/rustdesk | Uzak masaüstü; ilgisiz. |
| saadeghi/daisyui | Tailwind UI bileşenleri; ilgisiz. |
| sai2fast/zword | Tersine mühendislik motoru; ilgisiz. |
| samizdatco/skia-canvas | Node canvas çizim kütüphanesi; mevcut ReportLab hattı yeterli. |
| samuelgursky/davinci-resolve-mcp | DaVinci Resolve MCP; ilgisiz. |
| selahattinunlu/harika-github-repolari | Repo vitrin listesi; ilgisiz. |
| selahattinunlu/yt-music-cli | Terminal müzik çalar; ilgisiz. |
| serhii-londar/open-source-mac-os-apps | macOS uygulama listesi; ilgisiz. |
| sessionloops/pitchnet | Vokal tuning eklentisi; ilgisiz. |
| shadcn-ui/ui | React UI bileşenleri; ilgisiz. |
| sherlock-project/sherlock | Kullanıcı adı OSINT taraması; ilgisiz. |
| siddharthvaddem/openscreen | Tanıtım videosu/ekran kaydı; ilgisiz. |
| slab/quill | Zengin metin editörü; ilgisiz. |
| slidevjs/slidev | Markdown ile sunum; kendi slaytlarını işlemeye katkısı yok. |
| socketio/socket.io | Gerçek zamanlı iletişim; ilgisiz. |
| sonic-pi-net/sonic-pi | Kodla müzik; ilgisiz. |
| spin311/epic-free-games-claim | Ücretsiz oyun toplayıcı; ilgisiz. |
| storybookjs/storybook | UI bileşen geliştirme; ilgisiz. |
| storytold/filmcraft | Video editörü; ilgisiz. |
| storytold/lightcraft | Foto editörü; ilgisiz. |
| storytold/photocraft | Görsel editör; ilgisiz. |
| strapi/strapi | Headless CMS; ilgisiz. |
| sudiptacmd/homedroid | Android ev sunucusu; ilgisiz. |
| superdesigndev/treg | Ücretli araç-API ağ geçidi (SEO/scraping); ilgisiz. |
| sveltejs/svelte | Web UI derleyicisi; ilgisiz. |
| syncthing/syncthing | Dosya eşitleme; ilgisiz. |
| t8y2/dbx | Veritabanı istemcisi; ilgisiz. |
| t8y2/scoop-bucket | Scoop paket kovası; ilgisiz. |
| tailscale/tailcat | Şifreli tünel aracı; ilgisiz. |
| tailscale/tailscale | WireGuard VPN; ilgisiz. |
| thesysdev/openui | Generative UI framework; ilgisiz. |
| tianma-if/edgeever | Not uygulaması; ilgisiz. |
| tiann/idroid | Android'de iOS; ilgisiz. |
| tldraw/tldraw | Whiteboard SDK; ilgisiz. |
| tracer-cloud/opensre | CI hata ayıklama agent'ı; ilgisiz. |
| tradermonty/claude-trading-skills | Yatırım skill'leri; ilgisiz. |
| trailofbits/publications | Güvenlik yayın listesi; ilgisiz. |
| transmute-app/transmute | Dosya dönüştürücü; README erişilemedi (404), ilgisiz. |
| tremorlabs/tremor | Dashboard bileşenleri; ilgisiz. |
| triliumnext/trilium | Not uygulaması; ilgisiz. |
| trycua/cua | Computer-use araç seti; ilgisiz ve ağır. |
| tw93/mole | Mac temizlik aracı; ilgisiz. |
| twentyhq/twenty | Açık kaynak CRM; ilgisiz. |
| twitter/the-algorithm | Tavsiye algoritması kodu; ilgisiz. |
| umami-software/umami | Web analitiği; ilgisiz. |
| unslothai/unsloth | LLM fine-tune; GPU ister, hedef dışı. |
| upscayl/upscayl | Foto büyütme; ilgisiz. |
| usememos/memos | Not uygulaması; ilgisiz. |
| usesend/usesend | E-posta altyapısı; ilgisiz. |
| vercel-labs/agent-browser | Agent'a tarayıcı veren CLI; ağ kısıtlı, ilgisiz. |
| vercel-labs/agent-desktop | Masaüstü computer-use CLI; ilgisiz. |
| vincentwei1021/mg-styles-15 | Hareketli grafik video örnekleri; ilgisiz. |
| vogler/free-games-claimer | Ücretsiz oyun toplayıcı; ilgisiz. |
| voltagent/awesome-design-md | Site tasarım DESIGN.md'leri; ilgisiz. |
| vxcontrol/pentagi | Sızma testi sistemi; ilgisiz. |
| wan-video/wan2.2 | Video üretim modeli; GPU ister. |
| we-promise/sure | Kişisel finans uygulaması; ilgisiz. |
| webpro-nl/knip | JS/TS ölü kod bulucu; ilgisiz. |
| webstudio-is/webstudio | Site oluşturucu; ilgisiz. |
| whitetowerai/ohmygame | Oyun stüdyosu; ilgisiz. |
| wrong-nebula/forma | 3B modelleme motoru; ilgisiz. |
| wrong-nebula/sculta | 3B modelleme motoru; ilgisiz. |
| xiaoyouchr/ghost-downloader-3 | İndirme yöneticisi; ilgisiz. |
| yannicschuller/flowplan | Ekip çalışma alanı; ilgisiz. |
| yashwanthkamireddi/skykeep | iCloud istemcisi; ilgisiz. |
| yc-software/qm | Ekip agent altyapısı; ilgisiz. |
| yetone/magpie | Ücretli abonelikleri havuzlayan gateway; ücretsiz hedefe uymaz, masaüstü uygulama. |
| yetone/magpie-releases | Magpie sürüm derlemeleri; ilgisiz. |
| yihui-dev/awesome-opus5-5-videos | Claude ile video prompt listesi; hedef dışı. |
| yorukot/superfile | Terminal dosya yöneticisi; ilgisiz. |
| zeux/meshoptimizer | 3B mesh optimizasyonu; ilgisiz. |
| zhouxiaoka/autoclip | Video kırpma aracı; ilgisiz. |
| zhulinsen/daily_stock_analysis | Hisse analizi; ilgisiz. |
