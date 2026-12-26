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


# Java interface
class CategoryHierarchyInterface(object):
    

    def getLevel(self):
        raise NotImplementedError()
    

    def getLevelString(self):
        raise NotImplementedError()
    

    def getRoot(self):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    def getParent(self):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    @java_hints(level="int")
    def setLevel(self, level):
        raise NotImplementedError()
    

    @java_hints(categoryInterface="CategoryInterface")
    def setRoot(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
    

    @java_hints(categoryInterface="CategoryInterface")
    def setParent(self, categoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        raise NotImplementedError()
# from org.allbinary.business.category.CategoryInterface import CategoryInterface


