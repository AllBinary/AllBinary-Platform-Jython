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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
from ab.org.allbinary.logic.visual.transform.info.CompositeTransformInfoInterface import CompositeTransformInfoInterface


# Java interface
@java_inherited_overloads
class StoreThemeCategoryInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CategoryInterface, TableMappingInterface, ValidationInterface, CompositeTransformInfoInterface))
    

    @java_hints(themeValidation="ThemeValidation")
    def addTheme(self, themeValidation):
        from ab.org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation
        raise NotImplementedError()
    

    def getThemes(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.visual.theme.ThemeValidation import ThemeValidation


