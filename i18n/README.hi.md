<div align="center">

# 🌅 Creator Radar | काम की जानकारी, सीधे आप तक

<p><strong>AI कंटेंट रडार · सार्वजनिक स्रोतों से उपयोगी जानकारी छाँटकर, स्रोतों सहित ब्रीफ़ अपने रोज़मर्रा के माध्यमों पर पाएँ।</strong></p>

<p><img src="../assets/creator-radar-banner-en.svg" alt="Creator Radar banner" width="100%"></p>

<p>भाषा / Language: <a href="../../README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.fr.md">Français</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.ko.md">한국어</a></p>

</div>

मौजूदा स्रोतों में Bilibili, Google News, GDELT, Hacker News, Reddit, Telegram, GitHub और RSS / Atom शामिल हैं। जानकारी AI टूल, ऑटोमेशन, ऑफिस उत्पादकता, अंतरराष्ट्रीय अवसर, अतिरिक्त काम और शैक्षिक सामग्री से जुड़ी होती है। वर्तमान प्रोडक्शन सेटअप चीनी ब्रीफ़ WeChat पर भेजता है। कॉन्फ़िगरेशन के अनुसार Markdown, ईमेल, GitHub Pages और webhook भी इस्तेमाल किए जा सकते हैं।

## यह कैसे काम करता है

**इकट्ठा करें → दोहराव मिलाएँ → विषय के अनुसार बाँटें → मूल्यांकन और छँटाई करें → ब्रीफ़ बनाएँ → भेजें।** संपादकीय प्रोफ़ाइल तय करती है कि क्या चुनना है, कैसे जाँचना है और परिणाम कैसे लिखना है। रनटाइम सेटिंग स्रोत, समय अवधि, मॉडल और आइटम सीमा तय करती है। हर एकत्रित जानकारी ब्रीफ़ में शामिल नहीं होती।

![Horizon जानकारी प्रक्रिया: सार्वजनिक स्रोतों से सामग्री लेकर प्रोफ़ाइल नियमों के अनुसार छाँटना, ब्रीफ़ बनाना और भेजना।](../assets/creator-radar-principle-en.png)

यह चित्र सामान्य संरचना दिखाता है। किसी प्लेटफ़ॉर्म से जुड़ने के लिए उसका सार्वजनिक API, अनुमति और उपलब्ध adapter ज़रूरी है। इस परियोजना के मौजूदा स्रोत और भेजने का माध्यम जानने के लिए मुख्य चीनी README देखें।

## इंस्टॉल और डिप्लॉय

प्रोडक्शन वर्कफ़्लो GitHub Actions के Ubuntu runner पर चलता है और हर दिन बीजिंग समय रात 1:07 और सुबह 8:07 बजे के लिए निर्धारित है। आपका कंप्यूटर चालू रखना ज़रूरी नहीं है। AI सेवा की क्रेडेंशियल और WeChat लॉगिन सेशन GitHub Actions की सुरक्षित सेटिंग में रखें; उनकी असली वैल्यू सार्वजनिक repository में commit न करें।

Ubuntu पर Git, Python 3.12 और `uv` इंस्टॉल करें, repository clone करके `uv sync --locked` चलाएँ। `data/config.github.json` को स्थानीय, Git से अनदेखी `data/config.json` में कॉपी करें और AI क्रेडेंशियल केवल निजी वातावरण में सेट करें। WeChat लॉगिन के लिए `uv run horizon-wechat login`, फिर परीक्षण के लिए `uv run --locked python -m scripts.production run` चलाएँ।

पूरी गाइड और workflow diagram के लिए [चीनी मुख्य README](../../README.md) देखें।
