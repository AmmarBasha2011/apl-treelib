Last updated: 2026-12-04

# مكتبة treelib للغة APL

مكتبة treelib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `treelib`.

## التثبيت

```
عمار مكتبة تحميل treelib
```

أو من داخل مشروعك:

```apl
استورد treelib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `treelib`، فلازم تكون متسطبة:

```
pip install treelib
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 57، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تريليب_تري_تري` | `treelib.tree.Tree` | دالة |
| `تريليب_تري_تري_أضف_نود` | `treelib.tree.Tree.add_node` | دالة |
| `تريليب_تري_تري_إلى_جرافيز` | `treelib.tree.Tree.to_graphviz` | دالة |
| `تريليب_تري_تري_إلى_جسون` | `treelib.tree.Tree.to_json` | دالة |
| `تريليب_تري_تري_إلى_قاموس` | `treelib.tree.Tree.to_dict` | دالة |
| `تريليب_تري_تري_إنشاء_نود` | `treelib.tree.Tree.create_node` | دالة |
| `تريليب_تري_تري_احذف_سوبتري` | `treelib.tree.Tree.remove_subtree` | دالة |
| `تريليب_تري_تري_احذف_نود` | `treelib.tree.Tree.remove_node` | دالة |
| `تريليب_تري_تري_انسيستور` | `treelib.tree.Tree.ancestor` | دالة |
| `تريليب_تري_تري_باثس_إلى_ليفيس` | `treelib.tree.Tree.paths_to_leaves` | دالة |
| `تريليب_تري_تري_بارينت` | `treelib.tree.Tree.parent` | دالة |
| `تريليب_تري_تري_باست` | `treelib.tree.Tree.paste` | دالة |
| `تريليب_تري_تري_تشيلدرين` | `treelib.tree.Tree.children` | دالة |
| `تريليب_تري_تري_جلب_نود` | `treelib.tree.Tree.get_node` | دالة |
| `تريليب_تري_تري_حجم` | `treelib.tree.Tree.size` | دالة |
| `تريليب_تري_تري_حدّث_نود` | `treelib.tree.Tree.update_node` | دالة |
| `تريليب_تري_تري_ديبث` | `treelib.tree.Tree.depth` | دالة |
| `تريليب_تري_تري_رسيرتش` | `treelib.tree.Tree.rsearch` | دالة |
| `تريليب_تري_تري_ساف_2_ملف` | `treelib.tree.Tree.save2file` | دالة |
| `تريليب_تري_تري_سوبتري` | `treelib.tree.Tree.subtree` | دالة |
| `تريليب_تري_تري_سيبلينجس` | `treelib.tree.Tree.siblings` | دالة |
| `تريليب_تري_تري_شو` | `treelib.tree.Tree.show` | دالة |
| `تريليب_تري_تري_صفّي_نوديس` | `treelib.tree.Tree.filter_nodes` | دالة |
| `تريليب_تري_تري_فروم_طبّق` | `treelib.tree.Tree.from_map` | دالة |
| `تريليب_تري_تري_كل_نوديس` | `treelib.tree.Tree.all_nodes` | دالة |
| `تريليب_تري_تري_كل_نوديس_يتر` | `treelib.tree.Tree.all_nodes_itr` | دالة |
| `تريليب_تري_تري_ليفيس` | `treelib.tree.Tree.leaves` | دالة |
| `تريليب_تري_تري_ليفيل` | `treelib.tree.Tree.level` | دالة |
| `تريليب_تري_تري_لينك_باست_نود` | `treelib.tree.Tree.link_past_node` | دالة |
| `تريليب_تري_تري_موف_نود` | `treelib.tree.Tree.move_node` | دالة |
| `تريليب_تري_تري_ميرج` | `treelib.tree.Tree.merge` | دالة |
| `تريليب_تري_تري_هل_انسيستور` | `treelib.tree.Tree.is_ancestor` | دالة |
| `تريليب_تري_تري_هل_برانتش` | `treelib.tree.Tree.is_branch` | دالة |
| `تريليب_تري_تري_يحتوي` | `treelib.tree.Tree.contains` | دالة |
| `تريليب_تري_تري_يكسباند_تري` | `treelib.tree.Tree.expand_tree` | دالة |
| `تريليب_ميسك_ديبريكاتيد` | `treelib.misc.deprecated` | دالة |
| `تريليب_نود_نود` | `treelib.node.Node` | دالة |
| `تريليب_نود_نود_بريديسيسور` | `treelib.node.Node.predecessor` | دالة |
| `تريليب_نود_نود_حدّث_بوينتير` | `treelib.node.Node.update_bpointer` | دالة |
| `تريليب_نود_نود_حدّث_سوكسيسورس` | `treelib.node.Node.update_successors` | دالة |
| `تريليب_نود_نود_حدّث_فبوينتير` | `treelib.node.Node.update_fpointer` | دالة |
| `تريليب_نود_نود_ريسيت_بوينتيرس` | `treelib.node.Node.reset_pointers` | دالة |
| `تريليب_نود_نود_سوكسيسورس` | `treelib.node.Node.successors` | دالة |
| `تريليب_نود_نود_ضبط_بريديسيسور` | `treelib.node.Node.set_predecessor` | دالة |
| `تريليب_نود_نود_ضبط_سوكسيسورس` | `treelib.node.Node.set_successors` | دالة |
| `تريليب_نود_نود_ضبط_ينيتيال_تري_يد` | `treelib.node.Node.set_initial_tree_id` | دالة |
| `تريليب_نود_نود_كلون_بوينتيرس` | `treelib.node.Node.clone_pointers` | دالة |
| `تريليب_نود_نود_هل_روت` | `treelib.node.Node.is_root` | دالة |
| `تريليب_نود_نود_هل_ليف` | `treelib.node.Node.is_leaf` | دالة |
| `تريليب_يكسيبتيونس_دوبليكاتيد_نود_يد_خطأ` | `treelib.exceptions.DuplicatedNodeIdError` | دالة |
| `تريليب_يكسيبتيونس_لوب_خطأ` | `treelib.exceptions.LoopError` | دالة |
| `تريليب_يكسيبتيونس_لينك_باست_روت_نود_خطأ` | `treelib.exceptions.LinkPastRootNodeError` | دالة |
| `تريليب_يكسيبتيونس_مولتيبل_روت_خطأ` | `treelib.exceptions.MultipleRootError` | دالة |
| `تريليب_يكسيبتيونس_نود_ID_ابسينت_خطأ` | `treelib.exceptions.NodeIDAbsentError` | دالة |
| `تريليب_يكسيبتيونس_نود_بروبيرتي_ابسينت_خطأ` | `treelib.exceptions.NodePropertyAbsentError` | دالة |
| `تريليب_يكسيبتيونس_نود_بروبيرتي_خطأ` | `treelib.exceptions.NodePropertyError` | دالة |
| `تريليب_يكسيبتيونس_ينفاليد_ليفيل_رقم` | `treelib.exceptions.InvalidLevelNumber` | دالة |
| `تريليب_تري_تري_DEPTH` | `treelib.tree.Tree.DEPTH` | ثابت |
| `تريليب_تري_تري_ROOT` | `treelib.tree.Tree.ROOT` | ثابت |
| `تريليب_تري_تري_WIDTH` | `treelib.tree.Tree.WIDTH` | ثابت |
| `تريليب_تري_تري_زيجزاج` | `treelib.tree.Tree.ZIGZAG` | ثابت |
| `تريليب_نود_نود_ADD` | `treelib.node.Node.ADD` | ثابت |
| `تريليب_نود_نود_أدرج` | `treelib.node.Node.INSERT` | ثابت |
| `تريليب_نود_نود_احذف` | `treelib.node.Node.DELETE` | ثابت |
| `تريليب_نود_نود_ريبلاك` | `treelib.node.Node.REPLACE` | ثابت |
