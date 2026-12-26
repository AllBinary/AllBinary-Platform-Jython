# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.business.category.store.theme

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.category.Category import Category
from ab.org.allbinary.business.category.store.theme.StoreThemeCategoryInterface import StoreThemeCategoryInterface


@java_inherited_overloads
class StoreThemeCategory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Category, StoreThemeCategoryInterface))
    def _java_defaults(self):
        vars(self).setdefault("transformInfoInterface", None)
        vars(self).setdefault("themeVector", None)

    def _init_fields(self):
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
        if "themeVector" not in vars(self): self.themeVector = None

    def __init__(self, *args):
        if len(args) == 3:
            StoreThemeCategory._constructor3(self, *args)
        elif len(args) == 4:
            StoreThemeCategory.__jconstructor4(self, *args)
        elif len(args) == 5:
            StoreThemeCategory._constructor5(self, *args)

    def __jconstructor4(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "CategoryInterface" for base in type(args[2]).__mro__)) and (args[3] is None or any(base.__name__ == "CategoryPropertiesFactoryInterface" for base in type(args[3]).__mro__)):
            StoreThemeCategory._constructor4_1(self, *args)
        else:
            StoreThemeCategory._constructor4_2(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface", level="int")
    def _constructor3(self, transformInfoInterface, categoryPropertiesFactoryInterface, level):
        StoreThemeCategory._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(StoreThemeCategory, self).__init__(categoryPropertiesFactoryInterface, level)
        StoreThemeCategory._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.themeVector = BasicArrayListD()
    

    @java_hints(transformInfoInterface="TransformInfoInterface", rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface")
    def _constructor4_1(self, transformInfoInterface, rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface):
        StoreThemeCategory._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(StoreThemeCategory, self).__init__(rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        StoreThemeCategory._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.themeVector = BasicArrayListD()
    

    @java_hints(transformInfoInterface="TransformInfoInterface", node="Node", categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface", level="int")
    def _constructor4_2(self, transformInfoInterface, node, categoryPropertiesFactoryInterface, level):
        StoreThemeCategory._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Node import Node
        super(StoreThemeCategory, self).__init__(categoryPropertiesFactoryInterface, level)
        StoreThemeCategory._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.themeVector = BasicArrayListD()
        self.addThemes(node)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", node="Node", rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesFactoryInterface="CategoryPropertiesFactoryInterface")
    def _constructor5(self, transformInfoInterface, node, rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface):
        StoreThemeCategory._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Node import Node
        super(StoreThemeCategory, self).__init__(rootCategoryInterface, parentCategoryInterface, categoryPropertiesFactoryInterface)
        StoreThemeCategory._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.themeVector = BasicArrayListD()
        self.addThemes(node)
    

    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return self.transformInfoInterface
    

    # throws Exception
    @java_hints(node="Node")
    def addThemes(self, node):
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.visual.theme.ThemeData import ThemeData
        from ab.org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation
        from ab.org.allbinary.logic.visual.theme.ThemesData import ThemesData
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        themesNode = DomSearchHelper.getNode(ThemesData.getInstance().NAME, node.getChildNodes())
        nodeList = themesNode.getChildNodes()
        index = 0
        while index < nodeList.getLength():
            themeNode = nodeList.item(index)
            if java_compare_to(themeNode.getNodeName(), ThemeData.getInstance().NAME) == 0:
                self.themeVector.add(ThemeValidation(self, themeNode))
            index += 1
    

    @java_hints(themeValidation="ThemeValidation")
    def addTheme(self, themeValidation):
        from ab.org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation
        self.themeVector.add(themeValidation)
    

    def getThemes(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.themeVector
    

    # throws Exception
    def isValid(self):
        if not (java_super_call(super(StoreThemeCategory, self), "isValid")):
            return False
        return True
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.theme.ThemesData import ThemesData
        categoryHashMap = java_super_call(super(StoreThemeCategory, self), "toHashMap")
        categoryHashMap.put(ThemesData.getInstance().NAME, self.themeVector)
        return categoryHashMap
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        categoryVector = java_super_call(super(StoreThemeCategory, self), "toVector")
        return categoryVector
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.visual.theme.ThemeData import ThemeData
# from org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation
# from org.allbinary.logic.visual.theme.ThemesData import ThemesData
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


