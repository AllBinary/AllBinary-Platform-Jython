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
# package org.allbinary.business.category.properties

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface


# Java interface
@java_inherited_overloads
class CategoryPropertiesInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TableMappingInterface, ValidationInterface))
    

    @java_hints(value="str")
    def setValue(self, value):
        raise NotImplementedError()
    

    def getValue(self):
        raise NotImplementedError()
    

    # throws Exception
    def getWebAppPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(categoryHierarchyInterface="CategoryHierarchyInterface")
    def getPath(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    def getFileName(self):
        raise NotImplementedError()
    

    # throws Exception
    def isRoot(self):
        raise NotImplementedError()
    

    # throws Exception
    def isRealRoot(self):
        raise NotImplementedError()
# from org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
# from org.allbinary.logic.io.path.AbPath import AbPath


