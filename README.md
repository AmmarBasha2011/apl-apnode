Last updated: 2026-12-08

# مكتبة apnode للغة APL

مكتبة apnode للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `apnode`.

## التثبيت

```
عمار مكتبة تحميل apnode
```

أو من داخل مشروعك:

```apl
استورد apnode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `apnode`، فلازم تكون متسطبة:

```
pip install apnode
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ابنود_ريجيكسب_ريجيكسب` | `apnode.regexp.Regexp` | دالة |
| `ابنود_ريجيكسب_ريجيكسب_جد_طبّق` | `apnode.regexp.Regexp.find_map` | دالة |
| `ابنود_ريجيكسب_ريجيكسب_هل_طابق` | `apnode.regexp.Regexp.is_match` | دالة |
| `ابنود_ريجيكسب_ريجيكسب_هل_طابق_2` | `apnode.regexp.Regexp.is_match2` | دالة |
| `ابنود_قيمة_إنشاء_قيمة` | `apnode.value.create_value` | دالة |
| `ابنود_قيمة_قيمة` | `apnode.value.Value` | دالة |
| `ابنود_قيمة_قيمة_إلى_ريج` | `apnode.value.Value.to_reg` | دالة |
| `ابنود_قيمة_قيمة_إلى_صحيح` | `apnode.value.Value.to_int` | دالة |
| `ابنود_قيمة_قيمة_إلى_عشري` | `apnode.value.Value.to_float` | دالة |
| `ابنود_قيمة_قيمة_إلى_عشري_ويث_ير` | `apnode.value.Value.to_float_with_err` | دالة |
| `ابنود_قيمة_قيمة_إلى_نص` | `apnode.value.Value.to_str` | دالة |
| `ابنود_قيمة_قيمة_ستريب` | `apnode.value.Value.strip` | دالة |
| `ابنود_قيمة_قيمة_قسّم_حسب_سباك` | `apnode.value.Value.split_by_space` | دالة |
| `ابنود_نود_إنشاء_نود` | `apnode.node.create_node` | دالة |
| `ابنود_نود_جلب_قاموس_ويث_وك` | `apnode.node.get_dict_with_ok` | دالة |
| `ابنود_نود_قائمة_إلى_نود` | `apnode.node.list_to_node` | دالة |
| `ابنود_نود_نص_إلى_نود_تري` | `apnode.node.string_to_node_tree` | دالة |
| `ابنود_نود_نص_إلى_يندينت_نود` | `apnode.node.string_to_indent_node` | دالة |
| `ابنود_نود_نود` | `apnode.node.Node` | دالة |
| `ابنود_نود_نود_امسح_تشيلدرين` | `apnode.node.Node.clear_children` | دالة |
| `ابنود_نود_نود_انسخ` | `apnode.node.Node.copy` | دالة |
| `ابنود_نود_نود_برون` | `apnode.node.Node.prune` | دالة |
| `ابنود_نود_نود_تشيلدرين_إلى_تابل` | `apnode.node.Node.children_to_table` | دالة |
| `ابنود_نود_نود_تشيلدرين_إلى_نص` | `apnode.node.Node.children_to_string` | دالة |
| `ابنود_نود_نود_جد_تشيلدرين_معلومات_قيم` | `apnode.node.Node.find_children_info_values` | دالة |
| `ابنود_نود_نود_جد_تشيلدرين_معلومات_قيمة` | `apnode.node.Node.find_children_info_value` | دالة |
| `ابنود_نود_نود_جد_تشيلدرين_معلومات_نوديس` | `apnode.node.Node.find_children_info_nodes` | دالة |
| `ابنود_نود_نود_جلب_تشيلد_حسب_اسم` | `apnode.node.Node.get_child_by_name` | دالة |
| `ابنود_نود_نود_جلب_تشيلد_حسب_قيمة` | `apnode.node.Node.get_child_by_value` | دالة |
| `ابنود_نود_نود_جلب_تشيلد_حسب_قيمة_يكسب` | `apnode.node.Node.get_child_by_value_exp` | دالة |
| `ابنود_نود_نود_جلب_تشيلدرين_حسب_اسم` | `apnode.node.Node.get_children_by_name` | دالة |
| `ابنود_نود_نود_جلب_معلومات` | `apnode.node.Node.get_info` | دالة |
| `ابنود_نود_نود_ريكالكولات_ليفيل` | `apnode.node.Node.recalculate_level` | دالة |
| `ابنود_نود_نود_شريحة_تشيلدرين` | `apnode.node.Node.slice_children` | دالة |
| `ابنود_نود_نود_ضبط_اسم` | `apnode.node.Node.set_name` | دالة |
| `ابنود_نود_نود_ضبط_قيمة` | `apnode.node.Node.set_value` | دالة |
| `ابنود_نود_نود_قسّم_تشيلدرين` | `apnode.node.Node.split_children` | دالة |
| `ابنود_نود_نود_يحتوي` | `apnode.node.Node.contain` | دالة |
| `ابنود_نود_نود_يحتوي_سطر` | `apnode.node.Node.contain_line` | دالة |
| `ابنود_نود_نود_يكستراكت_قيمة` | `apnode.node.Node.extract_value` | دالة |
| `ابنود_نود_نود_يكستراكت_قيمة_معلومات` | `apnode.node.Node.extract_value_info` | دالة |
| `ابنود_نود_نود_يكستراكت_قيمة_معلومات_حسب_فونك` | `apnode.node.Node.extract_value_info_by_func` | دالة |
