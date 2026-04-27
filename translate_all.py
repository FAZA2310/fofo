import os

directory = os.getcwd()

translations = {
    "Request Access": "طلب انضمام",
    "Login": "تسجيل الدخول",
    "My Profile": "ملفي الشخصي",
    "Post Content": "نشر محتوى",
    "⚙ Admin Panel": "⚙ لوحة الإدارة",
    "Logout": "تسجيل الخروج",
    "Add a cover photo or video to personalise your page": "أضف صورة غلاف أو فيديو لتخصيص صفحتك",
    "📷 Device": "📷 الجهاز",
    "🔗 URL": "🔗 رابط",
    "🗑 Remove": "🗑 إزالة",
    "Invite Friends": "دعوة الأصدقاء",
    "Welcome to the Boukhedra Mine Cafe Community Platform!": "مرحباً بكم في منصة مجتمع مقهى منجم بوخضرة!",
    "News &amp; Updates": "الأخبار والتحديثات",
    "Official announcements, event updates, and media coverage from the mine.": "الإعلانات الرسمية وتحديثات الأحداث والتغطية الإعلامية من المنجم.",
    "Read More →": "اقرأ المزيد ←",
    "Photo Gallery": "معرض الصور",
    "Browse and share photos related to the mine and community events.": "تصفح وشارك الصور المتعلقة بالمنجم وأحداث المجتمع.",
    "View Gallery →": "عرض المعرض ←",
    "Document Center": "مركز المستندات",
    "Access important documents, safety guidelines, and official reports.": "الوصول إلى المستندات الهامة وإرشادات السلامة والتقارير الرسمية.",
    "Browse Docs →": "تصفح المستندات ←",
    "Discussion Board": "لوحة النقاش",
    "Engage in community discussions and share your thoughts.": "شارك في نقاشات المجتمع وشارك أفكارك.",
    "Join Discussion →": "انضم للنقاش ←",
    "Live Chat": "الدردشة الحية",
    "Real-time messaging and private conversations with fellow members.": "مراسلة فورية ومحادثات خاصة مع الأعضاء.",
    "Enter Chat →": "ادخل الدردشة ←",
    "Share updates, discussions, and files with the community.": "شارك التحديثات والنقاشات والملفات مع المجتمع.",
    "Create Post →": "إنشاء منشور ←",
    "Play live chess and chat with members and visitors simultaneously.": "العب الشطرنج المباشر ودردش مع الأعضاء والزوار في نفس الوقت.",
    "Play Now →": "العب الآن ←",
    "Active Members": "الأعضاء النشطون",
    "Community Posts": "منشورات المجتمع",
    "Safety Documents": "مستندات السلامة",
    "Live Support": "دعم مباشر",
    "Navigate": "التنقل",
    "Members": "الأعضاء",
    "Security": "الأمان",
    "🔒 All data is encrypted and stored securely.": "🔒 جميع البيانات مشفرة ومخزنة بأمان.",
    "🛡 This platform implements industry-standard security measures.": "🛡 تطبق هذه المنصة معايير الأمان الصناعية.",
    "Page Owner": "مالك الصفحة",
    "All invitations and memberships are reviewed and approved by the page owner or authorized members.": "تتم مراجعة جميع الدعوات والعضويات والموافقة عليها من قبل مالك الصفحة أو الأعضاء المصرح لهم.",
    "Built with care for the mining community.": "صُنع بعناية لمجتمع التعدين.",
    "Edit Text": "تعديل النص",
    "This change is only available to the <strong>page owner</strong>.": "هذا التغيير متاح فقط لـ <strong>مالك الصفحة</strong>.",
    "Value": "القيمة",
    "Cancel": "إلغاء",
    "Save": "حفظ",
    "Share the Boukhedra Mine Cafe with your contacts. All join requests are reviewed by the page owner or authorized members before access is granted.": "شارك مقهى منجم بوخضرة مع جهات اتصالك. تتم مراجعة جميع طلبات الانضمام قبل منح الوصول.",
    "🔒 Approval Required": "🔒 الموافقة مطلوبة",
    "Invited friends must submit a request and be approved by the page owner or an authorized member before joining.": "يجب على الأصدقاء المدعوين تقديم طلب والحصول على موافقة مالك الصفحة قبل الانضمام.",
    "Copy Link": "نسخ الرابط",
    "✅ Link copied to clipboard!": "✅ تم نسخ الرابط!",
    "Share on": "مشاركة عبر",
    "WhatsApp": "واتساب",
    "Facebook": "فيسبوك",
    "Telegram": "تيليجرام",
    "Twitter / X": "تويتر / X",
    "Email": "البريد",
    "SMS": "رسالة قصيرة",
    "Members Only": "للأعضاء فقط",
    "Open to All": "مفتوح للجميع"
}

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for en, ar in translations.items():
            content = content.replace(en, ar)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Translated {filename}")
