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
# package org.allbinary.business.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface


# Java interface
@java_inherited_overloads
class CategoryInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TableMappingInterface, ValidationInterface))
    

    def getChildNodes(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(categoryPropertiesInterface="CategoryPropertiesInterface")
    def addChildProperty(self, categoryPropertiesInterface):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        raise NotImplementedError()
    

    @java_hints(categoryInterface="CategoryInterface")
    def addChild(self, categoryInterface):
        raise NotImplementedError()
    

    @java_hints(categoryInterface="CategoryInterface")
    def removeChild(self, categoryInterface):
        raise NotImplementedError()
    

    # throws Exception
    def isLeaf(self):
        raise NotImplementedError()
    

    def getProperties(self):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        raise NotImplementedError()
    

    @java_hints(categoryPropertiesInterface="CategoryPropertiesInterface")
    def setProperties(self, categoryPropertiesInterface):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        raise NotImplementedError()
    

    def getHierarchy(self):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        raise NotImplementedError()
    

    @java_hints(categoryHierarchyInterface="CategoryHierarchyInterface")
    def setHierarchy(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        raise NotImplementedError()
    

    # throws Exception
    def getPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    def getFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    def getWebAppPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    def getRootFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    def log(self):
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
# from org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
# from org.allbinary.logic.io.path.AbPath import AbPath


