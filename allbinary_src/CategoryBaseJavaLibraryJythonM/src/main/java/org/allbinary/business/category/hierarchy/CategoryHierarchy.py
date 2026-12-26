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
# package org.allbinary.business.category.hierarchy

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface


class CategoryHierarchy(CategoryHierarchyInterface):

    def _init_fields(self):
        if "rootCategoryInterface" not in vars(self): self.rootCategoryInterface = None
        if "parentCategoryInterface" not in vars(self): self.parentCategoryInterface = None
        if "level" not in vars(self): self.level = 0

    def __init__(self, *args):
        if len(args) == 2:
            CategoryHierarchy._constructor2(self, *args)
        elif len(args) == 3:
            CategoryHierarchy.__jconstructor3(self, *args)

    def __jconstructor3(self, *args):
        if True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool):
            CategoryHierarchy._constructor3_1(self, *args)
        else:
            CategoryHierarchy._constructor3_2(self, *args)
    

    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface")
    def _constructor2(self, rootCategoryInterface, parentCategoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        CategoryHierarchy._init_fields(self)
        self.level = 0
        self.setRoot(rootCategoryInterface)
        self.setParent(parentCategoryInterface)
    

    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", level="int")
    def _constructor3_1(self, rootCategoryInterface, parentCategoryInterface, level):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        CategoryHierarchy._init_fields(self)
        self.level = level
        self.setRoot(rootCategoryInterface)
        self.setParent(parentCategoryInterface)
    

    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesHashMap="HashMap")
    def _constructor3_2(self, rootCategoryInterface, parentCategoryInterface, categoryPropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        CategoryHierarchy._init_fields(self)
        levelString = StringUtil.getInstance().getNonNull(categoryPropertiesHashMap.get(CategoryData.getInstance().LEVEL))
        self.level = int(int(levelString))
        self.setRoot(rootCategoryInterface)
        self.setParent(parentCategoryInterface)
    

    def getLevel(self):
        return self.level
    

    def getLevelString(self):
        return java_str(self.level)
    

    @java_hints(level="int")
    def setLevel(self, level):
        self.level = level
    

    @java_hints(categoryInterface="CategoryInterface")
    def setParent(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        self.parentCategoryInterface = categoryInterface
    

    @java_hints(categoryInterface="CategoryInterface")
    def setRoot(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        self.rootCategoryInterface = categoryInterface
    

    def getRoot(self):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        return self.rootCategoryInterface
    

    def getParent(self):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        return self.parentCategoryInterface
# from java.util.HashMap import HashMap
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.logic.string.StringUtil import StringUtil


