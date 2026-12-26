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
# package org.allbinary.business.category.properties.root

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.category.properties.root.RootCategoryPropertiesInterface import RootCategoryPropertiesInterface


class RootCategoryPropertiesAbstract(RootCategoryPropertiesInterface):

    def _init_fields(self):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        self.category = CategoryData.getInstance().ROOTCATEGORY
        self.fileName = (self.category if self.category is not None else "null") + java_str(AbPathData.getInstance().EXTENSION_SEP) + java_str(CategoryData.getInstance().UNCRYPTED_EXTENSION)
    

    def __init__(self):
        RootCategoryPropertiesAbstract._init_fields(self)
    

    def getKey(self):
        return self.getValue()
    

    def getValue(self):
        return self.category
    

    # throws Exception
    @java_hints(value="str")
    def setValue(self, value):
        raise Exception("No Value Allowed")
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(value="AbPath")
    def setRootFilePath_j1_1(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise RuntimeError()
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(value="str")
    def setRootFilePath_j1_2(self, value):
        raise Exception("No Value Allowed")

    def setRootFilePath(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbPath" for base in type(args[0]).__mro__)):
            return RootCategoryPropertiesAbstract.__dict__["setRootFilePath_j1_1"].__get__(self, RootCategoryPropertiesAbstract)(*args)
        if len(args) == 1:
            return RootCategoryPropertiesAbstract.__dict__["setRootFilePath_j1_2"].__get__(self, RootCategoryPropertiesAbstract)(*args)
        implementation = RootCategoryPropertiesAbstract.__dict__.get("setRootFilePath_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, RootCategoryPropertiesAbstract)(*args)
        return super(RootCategoryPropertiesAbstract, self).setRootFilePath(*args)
    

    # throws Exception
    def getRootFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise Exception("No Value Allowed")
    

    # throws Exception
    def isRealRoot(self):
        raise Exception("No A Real Root")
    

    # throws Exception
    def isRoot(self):
        raise Exception("Root but not implemented")
    

    # throws Exception
    @java_hints(categoryHierarchyInterface="CategoryHierarchyInterface")
    def getWebAppPath(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        raise Exception("Not Root")
    

    @java_hints(categoryHierarchyInterface="CategoryHierarchyInterface")
    def getPath(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath.createAbPath()
    

    def getFileName(self):
        return self.fileName
    

    def isValid(self):
        return True
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        categoryHashMap = StdUtil.getInstance().createHashMap()
        categoryHashMap.put(CategoryData.getInstance().NAME, self.category)
        return categoryHashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        categoryVector = BasicArrayListD()
        categoryVector.add(self.category)
        return categoryVector
    

    # throws Exception
    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    # throws Exception
    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def validationInfo(self):
        return None
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


