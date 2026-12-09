/* Akami Sushi — PT (default) / EN language switching */
(function () {
  "use strict";

  var DICT = {
    pt: {
      skip: "Saltar para o conteúdo",
      navlabel: "Navegação principal",
      footnavlabel: "Navegação do rodapé",
      nav_home: "Início", nav_menu: "Menu", nav_story: "A Nossa História",
      nav_gallery: "Galeria", nav_contact: "Contacto", book_table: "Reservar Mesa",
      book_table2: "Reservar Mesa", everyday_hours: "Todos os dias · 12:00–15:30 · 19:00–22:30",
      hero_title1: "A Arte da", hero_title2: "Cozinha Japonesa",
      hero_sub: "Descubra a arte do sushi, onde a apresentação excecional encontra a beleza da tradição culinária japonesa.",
      explore_menu: "Ver o Menu", reserve_table: "Reserve a Sua Mesa", scroll: "Deslize",
      everyday: "Todos os dias", everyday2: "Aberto todos os dias",
      story_eyebrow: "A Nossa História",
      story_title1: "Onde a Tradição Encontra a", story_title2: "Arte do Sushi",
      story_p1: "Bem-vindo ao Akami Sushi, onde os sabores japoneses modernos encontram o coração de Lisboa. Servimos sushi fresco e autêntico, preparado com ingredientes premium e hospitalidade calorosa.",
      story_p2: "Entre e encontre uma sala íntima iluminada por lanternas de papel — um espaço calmo onde cada prato é composto com cuidado, dos nossos rolos de autor ao sashimi fresco cortado na hora.",
      story_p3: "Seja um almoço tranquilo, um jantar com família e amigos, ou takeaway em casa, a nossa cozinha traz o ofício da cozinha japonesa até si, todos os dias.",
      discover_menu: "Descubra o Menu",
      sig_eyebrow: "Menu de Assinatura",
      sig_title1: "Feito à Mão,", sig_title2: "Servido com Graça",
      sig_lead: "Uma seleção da nossa cozinha — peixe fresco, arroz temperado e apresentação cuidada em cada peça. Pratos fotografados do nosso próprio menu.",
      sig1_h: "Sashimi", sig1_p: "Cortes frescos de salmão, atum, peixe branco e polvo — servidos com simplicidade para que a qualidade do peixe fale por si.",
      sig2_h: "Maki & Rolos", sig2_p: "Maki enrolado à mão, finalizado com tobiko, abacate e molhos delicados da casa.",
      sig3_h: "Rolos de Autor", sig3_p: "Os nossos rolos especiais e futo maki — camarão, abacate e molho da casa, apresentados com elegância.",
      sig4_p: "Poke de salmão com manga, abacate e maionese picante cremosa sobre arroz de sushi.",
      sig5_h: "Nigiri & Travessas", sig5_p: "Travessas generosas de nigiri e maki, e os nossos combinados — feitos para partilhar, apresentados para impressionar.",
      from: "desde",
      nav_order: "Pedir Online", hero_order: "Pedir Online",
      mob_book: "Reservar Mesa", mob_order: "Pedir Comida",
      ord_eyebrow: "Takeaway & Entrega",
      ord_title1: "O Seu Sushi Favorito.", ord_title2: "Entregue à Sua Porta.",
      ord_desc: "Desfrute da experiência Akami Sushi onde estiver. Explore o nosso menu e saboreie os seus pratos japoneses favoritos em casa. Encomende comodamente através da sua plataforma de entrega preferida.",
      ord_bolt_t: "Pedir com a Bolt Food", ord_uber_t: "Pedir com a Uber Eats", ord_glovo_t: "Pedir com a Glovo",
      ord_direct: "Peça diretamente:",
      ord_note: "A disponibilidade e os tempos de entrega são geridos por cada plataforma. Prefere levantar? Ligue-nos: <a href=\"tel:+351217160316\">+351 217 160 316</a>.",
      view_full_menu: "Ver Menu Completo", order_takeaway: "Pedir Takeaway",
      sig_note: "Menu completo com preços na página do menu — ou encomende via Bolt, Uber Eats e Glovo.",
      exp_eyebrow: "A Experiência",
      exp_title1: "Mais do que uma refeição —", exp_title2: "um ritual sereno",
      exp_stat: "Dias por semana<br>Almoço & jantar",
      exp1_h: "Frescura, primeiro", exp1_p: "Sushi e sashimi preparados na hora com ingredientes premium — a base de tudo o que servimos.",
      exp2_h: "Apresentação como arte", exp2_p: "Cada prato é composto com equilíbrio e contenção — cor, textura e espaço, na tradição japonesa.",
      exp3_h: "Hospitalidade calorosa e sem pressas", exp3_p: "Uma sala acolhedora para famílias, amigos e quem prova sushi pela primeira vez — para um almoço rápido ou um longo jantar.",
      exp4_h: "Almoço, jantar ou takeaway", exp4_p: "Jante connosco em Lisboa, ou desfrute de sushi de qualidade de restaurante em casa através dos nossos parceiros de entrega.",
      gal_eyebrow: "Galeria", gal_title1: "Momentos do",
      gal_lead: "Pratos, detalhes e ambiente — toque numa fotografia para a ver em tamanho real.",
      gal_c1: "Travessa de Assinatura", gal_c2: "Sashimi Fresco", gal_c3: "Sashimi sobre Gelo",
      gal_c4: "Maki de Salmão", gal_c5: "Uramaki de Salmão", gal_c6: "Nigiri de Atum",
      gal_c7: "Nigiri de Camarão", gal_c8: "Poke Bowl de Salmão", gal_c9: "Nigiri de Salmão",
      gal_c10: "Uramaki de Atum", gal_note: "Fotografias da nossa cozinha e sala",
      hours_eyebrow: "Horário de Funcionamento", hours_title: "Aberto Todos os Dias",
      lunch: "Almoço", dinner: "Jantar",
      lunch_p: "Serviço de almoço, de segunda a domingo. Sushi fresco e leve para a sua pausa no dia.",
      dinner_p: "Serviço de jantar, de segunda a domingo. Pratos sem pressas, travessas para partilhar, hospitalidade calorosa.",
      day_mon: "Segunda-feira", day_tue: "Terça-feira", day_wed: "Quarta-feira",
      day_thu: "Quinta-feira", day_fri: "Sexta-feira", day_sat: "Sábado", day_sun: "Domingo",
      day_mon_s: "Segunda", day_tue_s: "Terça", day_wed_s: "Quarta", day_thu_s: "Quinta",
      day_fri_s: "Sexta", day_sat_s: "Sábado", day_sun_s: "Domingo",
      open: "Aberto", today: "Hoje", vegan_tag: "Vegan",
      res_eyebrow: "Reservas", res_title1: "A Sua Mesa", res_title2: "Espera por Si",
      res_p: "Experimente a arte da cozinha japonesa. Reserve a sua mesa e junte-se a nós para uma refeição inesquecível.",
      prefer_call: "Prefere ligar?", or_whatsapp: "ou envie-nos mensagem no",
      contact_eyebrow: "Contacto e Localização",
      contact_title1: "Encontre-nos em", contact_title2: "Lisboa",
      address: "Morada", telephone: "Telefone", tel_sub: "Reservas e encomendas takeaway",
      hours_label: "Horário", hours_label2: "Horário de Funcionamento",
      contact_hours: "Todos os dias — Almoço 12:00–15:30 · Jantar 19:00–22:30",
      takeaway_label: "Takeaway — Parceiros de Entrega",
      directions: "Como Chegar",
      foot_about: "Cozinha japonesa autêntica no coração de Lisboa — sushi fresco, rolos de autor e hospitalidade calorosa, todos os dias.",
      explore: "Explorar", hours_nav: "Horário", foot_book: "Reservar Mesa — TheFork",
      contact: "Contacto", whatsapp_us: "Fale connosco no WhatsApp",
      privacy_policy: "Política de Privacidade", privacy_policy2: "Política de Privacidade",
      cookie_policy: "Política de Cookies", cookie_policy2: "Política de Cookies",
      cookie_settings: "Definições de Cookies", rights: "Todos os direitos reservados.",
      foot_hours_line: "Aberto todos os dias · 12:00–15:30 e 19:00–22:30",
      consent_title: "Valorizamos a sua privacidade",
      consent_text: "Utilizamos cookies estritamente necessários para o funcionamento do site e, com o seu consentimento, cookies de análise e publicidade para melhorar a sua experiência e medir o nosso desempenho. Pode aceitar tudo, rejeitar os cookies não essenciais, ou personalizar as suas preferências.",
      consent_essential: "Essenciais (sempre ativos)", consent_analytics: "Análise", consent_ads: "Publicidade",
      consent_accept: "Aceitar tudo", consent_reject: "Rejeitar não essenciais",
      consent_customize: "Personalizar", consent_save: "Guardar preferências",
      burger_open: "Abrir menu", burger_close: "Fechar menu",
      title_home: "Akami Sushi Lisboa — A Arte da Cozinha Japonesa",
      desc_home: "Akami Sushi, Lisboa — cozinha japonesa autêntica no coração da cidade. Sushi fresco, sashimi e rolos de autor. Aberto todos os dias: almoço 12:00–15:30, jantar 19:00–22:30. Reserve a sua mesa.",
      status_open_lunch: "Aberto agora · Almoço até às {t}",
      status_open_dinner: "Aberto agora · Jantar até às {t}",
      status_opens_lunch: "Abre hoje ao almoço · 12:00",
      status_reopens_dinner: "Reabre para o jantar · 19:00",
      status_closed: "Fechado · Amanhã ao almoço · 12:00",
      /* menu page */
      m_title_home: "Menu — Akami Sushi Lisboa",
      m_eyebrow: "Menu", m_heading1: "O Nosso", m_heading2: "Menu",
      m_lead: "Sushi fresco, sashimi, rolos de autor, pratos quentes e poke — preparados à mão, todos os dias.",
      m_note_allergen: "Informações sobre alergénios: disponível na nossa equipa em sala. Informe-nos de qualquer alergia ou intolerância.",
      m_back_home: "Voltar ao início",
      tab_digital: "Menu Digital", tab_original: "Menu Original",
      orig_title: "O Nosso Menu Original",
      orig_lead: "As páginas originais do nosso menu, tal como impressas. Toque numa página para a ampliar e ler em detalhe.",
      orig_hint: "Toque para ampliar", orig_back_digital: "Ver o Menu Digital",
      orig_enlarge: "Ampliar",
      pg1: "Página 1 · Entradas", pg2: "Página 2 · Sashimi & Nigiri",
      pg3: "Página 3 · Hot Rolls & Futo Maki", pg4: "Página 4 · Poke & Combinados",
      pg5: "Página 5 · Pratos Quentes",
      cat_starters: "Entradas", cat_sashimi: "Sashimi (5 un.)", cat_nigiri: "Nigiri (4 un.)",
      cat_gunkan: "Gunkan e Rolos (3 un.)", cat_maki: "Maki — Hosso Maki (8 un.)",
      cat_temaki: "Temaki — Rolos à Mão (2 un.)", cat_tempura: "Tempuraki",
      cat_hotrolls: "Hot Rolls de Sushi (8 un. fritos)", cat_futo: "Futo Maki",
      cat_poke: "Poke Bowl", cat_combo: "Combinados — Mix Platter",
      cat_hot: "Pratos Quentes", cat_sides: "Acompanhamentos",
      pcs: "un.",
      /* policy pages */
      pol_back: "← Voltar ao site",
      pol_priv_h1: "Política de Privacidade",
      pol_priv_intro: "Esta política descreve como o Akami Sushi trata os dados pessoais recolhidos através deste site (akamisushi.pt), em conformidade com o Regulamento Geral sobre a Proteção de Dados (RGPD).",
      pol_priv_controller: "Responsável pelo tratamento",
      pol_priv_controller_t: "Akami Sushi, R. Conselheiro José Silvestre Ribeiro 8A, 1600-431 Lisboa — Telefone: +351 217 160 316.",
      pol_priv_data: "Dados que recolhemos",
      pol_priv_data_t: "Este site não recolhe dados através de formulários. Com o seu consentimento, utilizamos cookies de análise e publicidade da Google (Google Analytics/Google Ads) que podem recolher o endereço IP, tipo de dispositivo e páginas visitadas. As reservas são processadas pelo TheFork, que atua como responsável independente pelos dados da reserva.",
      pol_priv_cookies: "Cookies",
      pol_priv_cookies_t: "Só carregamos cookies não essenciais após o seu consentimento. Pode alterar as suas preferências a qualquer momento através do botão «Definições de Cookies» no rodapé. Consulte a nossa Política de Cookies para mais detalhes.",
      pol_priv_rights: "Os seus direitos",
      pol_priv_rights_t: "Nos termos do RGPD, pode solicitar o acesso, retificação, apagamento, oposição e portabilidade dos seus dados pessoais. Para exercer estes direitos, contacte-nos por telefone. Tem ainda o direito de apresentar reclamação à autoridade de controlo: Comissão Nacional de Proteção de Dados (CNPD).",
      pol_cook_h1: "Política de Cookies",
      pol_cook_intro: "Este site utiliza cookies para funcionar e, com o seu consentimento, para análise e publicidade. Um cookie é um pequeno ficheiro guardado no seu dispositivo quando visita um site.",
      pol_cook_essential: "Cookies essenciais",
      pol_cook_essential_t: "Necessários para o funcionamento básico do site (por exemplo, guardar a sua preferência de idioma e de consentimento). Não requerem consentimento.",
      pol_cook_analytics: "Cookies de análise",
      pol_cook_analytics_t: "Ajudam-nos a compreender como os visitantes utilizam o site (ex.: Google Analytics). Só são ativados com o seu consentimento.",
      pol_cook_ads: "Cookies de publicidade",
      pol_cook_ads_t: "Utilizados pela Google para medir campanhas publicitárias (Google Ads). Só são ativados com o seu consentimento.",
      pol_cook_manage: "Gerir as suas preferências",
      pol_cook_manage_t: "Pode aceitar tudo, rejeitar os cookies não essenciais ou personalizar as suas escolhas no aviso de consentimento, e alterar a sua decisão a qualquer momento através do botão «Definições de Cookies» no rodapé do site.",
      pol_updated: "Última atualização: dezembro de 2026."
    },
    en: {
      skip: "Skip to content",
      navlabel: "Main navigation",
      footnavlabel: "Footer navigation",
      nav_home: "Home", nav_menu: "Menu", nav_story: "Our Story",
      nav_gallery: "Gallery", nav_contact: "Contact", book_table: "Book a Table",
      book_table2: "Book a Table", everyday_hours: "Every day · 12:00–15:30 · 19:00–22:30",
      hero_title1: "The Art of", hero_title2: "Japanese Dining",
      hero_sub: "Discover the art of sushi, where exceptional presentation meets the beauty of Japanese culinary tradition.",
      explore_menu: "Explore Our Menu", reserve_table: "Reserve Your Table", scroll: "Scroll",
      everyday: "Every day", everyday2: "Open every day",
      story_eyebrow: "Our Story",
      story_title1: "Where Tradition Meets the", story_title2: "Art of Sushi",
      story_p1: "Welcome to Akami Sushi, where modern Japanese flavours meet the heart of Lisbon. We serve fresh, authentic sushi prepared with premium ingredients and warm hospitality.",
      story_p2: "Step inside and you will find an intimate room lit by paper lanterns — a calm space where every plate is composed with care, from our signature rolls to fresh sashimi cut to order.",
      story_p3: "Whether it is a relaxed lunch, an evening dinner with family and friends, or a quiet takeaway at home, our kitchen brings the craft of Japanese dining to you, every single day.",
      discover_menu: "Discover the Menu",
      sig_eyebrow: "Signature Menu",
      sig_title1: "Crafted by Hand,", sig_title2: "Served with Grace",
      sig_lead: "A selection from our kitchen — fresh fish, seasoned rice and meticulous presentation in every piece. Photographed dishes from our own menu.",
      sig1_h: "Sashimi", sig1_p: "Fresh cuts of salmon, tuna, white fish and octopus — served simply so the quality of the fish speaks for itself.",
      sig2_h: "Maki & Rolls", sig2_p: "Hand-rolled maki finished with tobiko, avocado and delicate house sauces.",
      sig3_h: "Signature Rolls", sig3_p: "Our special rolls and futo maki — shrimp, avocado and house sauce, presented with elegance.",
      sig4_p: "Salmon poke with mango, avocado and creamy spicy mayonnaise over sushi rice.",
      sig5_h: "Nigiri & Platters", sig5_p: "Generous platters of nigiri and maki, and our combinations — made to share, presented to impress.",
      from: "from",
      nav_order: "Order Online", hero_order: "Order Online",
      mob_book: "Book Table", mob_order: "Order Food",
      ord_eyebrow: "Takeaway & Delivery",
      ord_title1: "Your Favourite Sushi.", ord_title2: "Delivered.",
      ord_desc: "Enjoy the Akami Sushi experience wherever you are. Explore our menu and enjoy your favourite Japanese dishes at home. Order conveniently through your preferred delivery platform.",
      ord_bolt_t: "Order with Bolt Food", ord_uber_t: "Order with Uber Eats", ord_glovo_t: "Order with Glovo",
      ord_direct: "Order directly:",
      ord_note: "Availability and delivery times are managed by each platform. Prefer to collect? Call us: <a href=\"tel:+351217160316\">+351 217 160 316</a>.",
      view_full_menu: "View Full Menu", order_takeaway: "Order Takeaway",
      sig_note: "Full menu with prices on the menu page — or order via Bolt, Uber Eats and Glovo.",
      exp_eyebrow: "The Dining Experience",
      exp_title1: "More Than a Meal —", exp_title2: "a Quiet Ritual",
      exp_stat: "Days a week<br>Lunch & dinner",
      exp1_h: "Freshness, First", exp1_p: "Sushi and sashimi prepared to order with premium ingredients — the foundation of everything we serve.",
      exp2_h: "Presentation as Art", exp2_p: "Each plate is composed with balance and restraint — colour, texture and negative space, in the Japanese tradition.",
      exp3_h: "Warm, Unhurried Hospitality", exp3_p: "A welcoming room for families, friends and first-time sushi lovers alike — for a quick lunch or a long dinner.",
      exp4_h: "Lunch, Dinner or Takeaway", exp4_p: "Dine with us in Lisbon, or enjoy restaurant-quality sushi at home through our delivery partners.",
      gal_eyebrow: "Gallery", gal_title1: "Moments from",
      gal_lead: "Plates, details and atmosphere — tap any photograph to view it in full.",
      gal_c1: "Signature Platter", gal_c2: "Fresh Sashimi", gal_c3: "Sashimi on Ice",
      gal_c4: "Salmon Maki", gal_c5: "Salmon Uramaki", gal_c6: "Tuna Nigiri",
      gal_c7: "Shrimp Nigiri", gal_c8: "Salmon Poke Bowl", gal_c9: "Salmon Nigiri",
      gal_c10: "Tuna Uramaki", gal_note: "Photographs from our kitchen and dining room",
      hours_eyebrow: "Opening Hours", hours_title: "Open Every Day",
      lunch: "Lunch", dinner: "Dinner",
      lunch_p: "Midday service, Monday to Sunday. Fresh, light sushi for your pause in the day.",
      dinner_p: "Evening service, Monday to Sunday. Unhurried plates, shared platters, warm hospitality.",
      day_mon: "Monday", day_tue: "Tuesday", day_wed: "Wednesday",
      day_thu: "Thursday", day_fri: "Friday", day_sat: "Saturday", day_sun: "Sunday",
      day_mon_s: "Monday", day_tue_s: "Tuesday", day_wed_s: "Wednesday", day_thu_s: "Thursday",
      day_fri_s: "Friday", day_sat_s: "Saturday", day_sun_s: "Sunday",
      open: "Open", today: "Today", vegan_tag: "Vegan",
      res_eyebrow: "Reservations", res_title1: "Your Table", res_title2: "Awaits",
      res_p: "Experience the art of Japanese dining. Reserve your table and join us for an unforgettable meal.",
      prefer_call: "Prefer to call?", or_whatsapp: "or message us on",
      contact_eyebrow: "Contact & Location",
      contact_title1: "Find Us in", contact_title2: "Lisbon",
      address: "Address", telephone: "Telephone", tel_sub: "Reservations & takeaway orders",
      hours_label: "Opening Hours", hours_label2: "Opening Hours",
      contact_hours: "Every day — Lunch 12:00–15:30 · Dinner 19:00–22:30",
      takeaway_label: "Takeaway — Delivery Partners",
      directions: "Get Directions",
      foot_about: "Authentic Japanese cuisine in the heart of Lisbon — fresh sushi, signature rolls and warm hospitality, every day.",
      explore: "Explore", hours_nav: "Opening Hours", foot_book: "Book a Table — TheFork",
      contact: "Contact", whatsapp_us: "Message us on WhatsApp",
      privacy_policy: "Privacy Policy", privacy_policy2: "Privacy Policy",
      cookie_policy: "Cookie Policy", cookie_policy2: "Cookie Policy",
      cookie_settings: "Cookie Settings", rights: "All rights reserved.",
      foot_hours_line: "Open every day · 12:00–15:30 & 19:00–22:30",
      consent_title: "We value your privacy",
      consent_text: "We use strictly necessary cookies for the site to function and, with your consent, analytics and advertising cookies to improve your experience and measure our performance. You can accept all, reject non-essential cookies, or customise your preferences.",
      consent_essential: "Essential (always on)", consent_analytics: "Analytics", consent_ads: "Advertising",
      consent_accept: "Accept all", consent_reject: "Reject non-essential",
      consent_customize: "Customise", consent_save: "Save preferences",
      burger_open: "Open menu", burger_close: "Close menu",
      title_home: "Akami Sushi Lisbon — The Art of Japanese Dining",
      desc_home: "Akami Sushi, Lisbon — authentic Japanese cuisine in the heart of the city. Fresh sushi, sashimi and signature rolls. Open every day: lunch 12:00–15:30, dinner 19:00–22:30. Book your table.",
      status_open_lunch: "Open now · Lunch until {t}",
      status_open_dinner: "Open now · Dinner until {t}",
      status_opens_lunch: "Opens today at Lunch · 12:00",
      status_reopens_dinner: "Reopens for Dinner · 19:00",
      status_closed: "Closed · Back tomorrow at Lunch · 12:00",
      m_title_home: "Menu — Akami Sushi Lisbon",
      m_eyebrow: "Menu", m_heading1: "Our", m_heading2: "Menu",
      m_lead: "Fresh sushi, sashimi, signature rolls, hot dishes and poke — prepared by hand, every day.",
      m_note_allergen: "Allergen information: available from our team in the restaurant. Please let us know about any allergy or intolerance.",
      m_back_home: "Back to home",
      tab_digital: "Digital Menu", tab_original: "Original Menu",
      orig_title: "Our Original Menu",
      orig_lead: "The original pages of our menu, exactly as printed. Tap a page to enlarge it and read it in detail.",
      orig_hint: "Tap to enlarge", orig_back_digital: "View the Digital Menu",
      orig_enlarge: "Enlarge",
      pg1: "Page 1 · Starters", pg2: "Page 2 · Sashimi & Nigiri",
      pg3: "Page 3 · Hot Rolls & Futo Maki", pg4: "Page 4 · Poke & Combinations",
      pg5: "Page 5 · Hot Dishes",
      cat_starters: "Starters", cat_sashimi: "Sashimi (5 pcs)", cat_nigiri: "Nigiri (4 pcs)",
      cat_gunkan: "Gunkan & Rolls (3 pcs)", cat_maki: "Maki — Hosso Maki (8 pcs)",
      cat_temaki: "Temaki — Hand Rolls (2 pcs)", cat_tempura: "Tempuraki",
      cat_hotrolls: "Sushi Hot Rolls (8 fried units)", cat_futo: "Futo Maki",
      cat_poke: "Poke Bowl", cat_combo: "Combinations — Mix Platter",
      cat_hot: "Hot Dishes", cat_sides: "Side Dishes",
      pcs: "pcs",
      pol_back: "← Back to the site",
      pol_priv_h1: "Privacy Policy",
      pol_priv_intro: "This policy describes how Akami Sushi handles personal data collected through this website (akamisushi.pt), in accordance with the General Data Protection Regulation (GDPR).",
      pol_priv_controller: "Data controller",
      pol_priv_controller_t: "Akami Sushi, R. Conselheiro José Silvestre Ribeiro 8A, 1600-431 Lisbon — Telephone: +351 217 160 316.",
      pol_priv_data: "Data we collect",
      pol_priv_data_t: "This website does not collect data through forms. With your consent, we use Google analytics and advertising cookies (Google Analytics/Google Ads) which may collect your IP address, device type and pages visited. Reservations are processed by TheFork, which acts as an independent controller for booking data.",
      pol_priv_cookies: "Cookies",
      pol_priv_cookies_t: "We only load non-essential cookies after your consent. You can change your preferences at any time via the «Cookie Settings» button in the footer. See our Cookie Policy for details.",
      pol_priv_rights: "Your rights",
      pol_priv_rights_t: "Under the GDPR, you may request access to, rectification, erasure, restriction of, objection to, and portability of your personal data. To exercise these rights, contact us by telephone. You also have the right to complain to the supervisory authority: Comissão Nacional de Proteção de Dados (CNPD).",
      pol_cook_h1: "Cookie Policy",
      pol_cook_intro: "This website uses cookies to function and, with your consent, for analytics and advertising. A cookie is a small file stored on your device when you visit a website.",
      pol_cook_essential: "Essential cookies",
      pol_cook_essential_t: "Necessary for the basic functioning of the site (for example, remembering your language and consent preferences). These do not require consent.",
      pol_cook_analytics: "Analytics cookies",
      pol_cook_analytics_t: "Help us understand how visitors use the site (e.g. Google Analytics). Only enabled with your consent.",
      pol_cook_ads: "Advertising cookies",
      pol_cook_ads_t: "Used by Google to measure advertising campaigns (Google Ads). Only enabled with your consent.",
      pol_cook_manage: "Manage your preferences",
      pol_cook_manage_t: "You can accept all, reject non-essential cookies, or customise your choices in the consent notice, and change your decision at any time via the «Cookie Settings» button in the site footer.",
      pol_updated: "Last updated: December 2026."
    }
  };

  /* Menu item description translations (EN) keyed by data-i18n-d */
  var MENU_EN = {
    d_miso: "Traditional Japanese soup with seaweed, tofu and green onions.",
    d_wakami_salad: "Fresh seaweed salad with a light, tangy dressing.",
    d_carpaccio: "Thinly sliced fresh salmon, delicately seasoned.",
    d_tataki_tuna: "Lightly seared tuna slices with a touch of seasoning.",
    d_tataki_salmon: "Lightly seared salmon slices, rich and tender.",
    d_gyoza: "Juicy pork dumplings, pan-fried to perfection.",
    d_salmon_avocado_salad: "Fresh salmon and avocado with spicy mayo sauce.",
    d_kimuchi_salmon: "Spicy marinated salmon with kimchi flavour.",
    d_kimuchi_mistu: "Spicy mix of salmon, tuna and white fish with kimchi flavour.",
    d_tuna_ceviche: "Fresh tuna marinated in citrus and spices.",
    d_salmon_ceviche: "Fresh salmon marinated in citrus and spices.",
    d_sashimi_salmon: "5 pieces of fresh salmon sashimi.",
    d_sashimi_tuna: "5 pieces of fresh tuna sashimi.",
    d_sashimi_white: "5 pieces of white fish sashimi.",
    d_sashimi_octopus: "5 pieces of octopus sashimi.",
    d_gunkan_rolos_salmon: "Rice wrapped with salmon, spicy mayonnaise, sesame seeds, chives.",
    d_gunkan_rolos_tuna: "Rice wrapped with tuna, spicy mayonnaise, sesame seeds, chives.",
    d_nigiri_flamengo: "Salmon flambé nigiri with teriyaki sauce.",
    d_temaki_salmon: "With salmon, sesame and mayonnaise.",
    d_temaki_tuna: "With tuna, sesame and mayonnaise.",
    d_temaki_ebi: "With shrimp, sesame and mayonnaise.",
    d_temaki_salmon_cheese: "With salmon, cheese and sesame.",
    d_temaki_spicy_tuna: "With spicy tuna and sesame.",
    d_temaki_veg: "With avocado, mango, cucumber, lettuce.",
    d_tempura_prawn: "5 pieces.",
    d_tempura_veg: "6 pieces.",
    d_panko_prawn: "5 pieces.",
    d_spring_veg: "5 pieces.",
    d_spring_prawn: "5 pieces.",
    d_panko_chicken: "Breaded chicken.",
    d_golden_california: "With salmon, cheese, tempura flakes, spicy mayonnaise sauce.",
    d_maki_queijo: "With cheese and teriyaki sauce.",
    d_california_frito: "With teriyaki sauce.",
    d_maki_salmon_frito: "With teriyaki sauce.",
    d_salmon_futo: "With salmon, avocado, cucumber, mango, cream cheese.",
    d_tuna_futo: "With tuna, crab sticks, cucumber, avocado, mayonnaise.",
    d_akami_futo: "With salmon, tuna, cucumber, mango, lettuce, red tobiko, spicy mayonnaise, chives.",
    d_poke_salmon: "With sushi rice, salmon, avocado, mango, salmon Phil's, spicy mayonnaise sauce, sesame, chives.",
    d_poke_tuna: "With sushi rice, tuna, avocado, edamame, onion, kimuchi, red tobiko, togarashi.",
    d_poke_veg: "With sushi rice, avocado, mango, fried tofu, edamame, wakami, sweet chilli sauce, sesame, chives.",
    d_poke_crispy_prawn: "With sushi rice, ebi, red onion, edamame, panko prawn, apple, spicy mayonnaise.",
    d_poke_crispy_chicken: "With sushi rice, panko chicken, green apple, edamame, avocado, spicy mayonnaise.",
    d_combo1: "Sushi (6 pcs) · Nigiri (4 pcs) · Gunkan (2 pcs) · Salmon Sashimi (4 pcs) · Maki (4 pcs).",
    d_combo2: "Sushi (8 pcs), Nigiri (6 pcs), Gunkan (2 pcs), Salmon Sashimi (4 pcs), Tuna Sashimi (4 pcs), Maki (4 pcs), Hot Maki (4 pcs).",
    d_combo3: "Sushi (12 pcs), Nigiri (6 pcs), Gunkan (4 pcs), Salmon Sashimi (5 pcs), Tuna Sashimi (5 pcs), Maki (8 pcs), Hot Maki (4 pcs), Hot Roll (4 pcs).",
    d_combo_braseado: "Sushi (12 pcs), Nigiri (4 pcs), Sashimi (5 pcs), Hot Maki (4 pcs).",
    d_hot_lovers: "Hot Roll (4 pcs), Hot Maki (4 pcs), Breaded Prawns (4 pcs), Gyoza (4 pcs), Breaded Shrimp (4 pcs), Prawns Tempura (4 pcs).",
    d_sashimi_lovers: "Salmon (5 pcs), Tuna (5 pcs), White Fish (5 pcs), Octopus (5 pcs).",
    d_teppanyaki_chicken: "With chicken thighs, white onion, red capsicum, green capsicum, carrot, spring onions, sesame seeds, soy garlic sauce.",
    d_teppanyaki_prawn: "With prawn, white onion, red capsicum, green capsicum, carrot, spring onions, sesame seeds, soy garlic sauce.",
    d_fried_rice_chicken: "Fried rice with chicken, garlic and soy sauce.",
    d_fried_rice_prawn: "Fried rice with shrimp, garlic and soy sauce.",
    d_fried_rice_veg: "Fried rice with vegetables, garlic and soy sauce."
  };

  function getLang() {
    try {
      var q = new URLSearchParams(window.location.search).get("lang");
      if (q === "en" || q === "pt") return q;
      var saved = localStorage.getItem("akami-lang");
      if (saved === "en" || saved === "pt") return saved;
    } catch (e) { /* storage unavailable */ }
    return "pt";
  }

  var lang = getLang();
  window.AkamiLang = lang;
  window.AkamiT = function (key) {
    return (DICT[lang] && DICT[lang][key]) || DICT.pt[key] || key;
  };
  window.AkamiMenuDescEn = MENU_EN;

  function fmtPrice(v) {
    return lang === "en" ? v.replace(",", ".") : v;
  }
  window.AkamiPrice = fmtPrice;

  function apply() {
    var d = DICT[lang];
    document.documentElement.lang = lang === "pt" ? "pt-PT" : "en";
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var k = el.getAttribute("data-i18n");
      if (d[k]) el.innerHTML = d[k];
    });
    document.querySelectorAll("[data-i18n-d]").forEach(function (el) {
      var k = el.getAttribute("data-i18n-d");
      if (lang === "en" && MENU_EN[k]) el.textContent = MENU_EN[k];
      else if (el.getAttribute("data-pt")) el.textContent = el.getAttribute("data-pt");
    });
    document.querySelectorAll("[data-price]").forEach(function (el) {
      var v = el.getAttribute("data-price"); /* stored as PT decimal comma */
      el.textContent = fmtPrice(v) + " €";
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      var k = el.getAttribute("data-i18n-aria");
      if (d[k]) el.setAttribute("aria-label", d[k]);
    });
    document.querySelectorAll("[data-lang-btn]").forEach(function (b) {
      var active = b.getAttribute("data-lang-btn") === lang;
      b.setAttribute("aria-pressed", String(active));
      b.classList.toggle("active", active);
    });
    /* page title/meta */
    var isMenu = document.body.getAttribute("data-page") === "menu";
    var titleEl = document.querySelector("title");
    if (titleEl) {
      if (isMenu) titleEl.textContent = d.m_title_home;
      else if (document.body.getAttribute("data-page") === "home" && d.title_home) titleEl.textContent = d.title_home;
    }
    var burger = document.getElementById("burger");
    if (burger && burger.getAttribute("aria-expanded") !== "true") {
      burger.setAttribute("aria-label", d.burger_open || "Menu");
    }
    /* lightbox caption refresh handled by script.js via langchange */
    window.AkamiLang = lang;
    document.dispatchEvent(new CustomEvent("akami:langchange", { detail: { lang: lang } }));
  }

  function setLang(l) {
    lang = l === "en" ? "en" : "pt";
    window.AkamiLang = lang;
    try { localStorage.setItem("akami-lang", lang); } catch (e) {}
    apply();
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest("[data-lang-btn]") : null;
    if (btn) setLang(btn.getAttribute("data-lang-btn"));
  });

  apply();
  window.AkamiSetLang = setLang;
})();
