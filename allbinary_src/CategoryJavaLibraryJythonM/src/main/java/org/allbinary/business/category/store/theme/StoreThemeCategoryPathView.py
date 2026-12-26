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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.category.CategoryView import CategoryView
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


@java_inherited_overloads
class StoreThemeCategoryPathView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CategoryView, DomNodeInterface))
    

    @java_hints(categoryInterface="StoreThemeCategoryInterface")
    def __init__(self, categoryInterface):
        super(StoreThemeCategoryPathView, self).__init__(categoryInterface)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.theme.ThemeInterface import ThemeInterface
        from ab.org.allbinary.logic.visual.theme.ThemePropertiesView import ThemePropertiesView
        from ab.org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(StoreThemeCategoryPathView, self), "toXmlNode", document)
        storeThemeCategoryInterface = self.getCategoryInterface()
        themeArray = storeThemeCategoryInterface.getThemes().toArray()
        size = len(themeArray)
        for i in range(0, size):
            themeValidation = themeArray[i]
            domNodeInterface = ThemePropertiesView(themeValidation)
            node.appendChild(domNodeInterface.toXmlNode(document))
        return node
# from org.allbinary.logic.visual.theme.ThemeInterface import ThemeInterface
# from org.allbinary.logic.visual.theme.ThemePropertiesView import ThemePropertiesView
# from org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


