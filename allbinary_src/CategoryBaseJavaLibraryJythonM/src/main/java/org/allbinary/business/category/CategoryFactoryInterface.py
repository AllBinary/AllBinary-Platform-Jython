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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class CategoryFactoryInterface(object):
    

    def getRootInstance_j0(self):
        raise NotImplementedError()
    

    @java_hints(categoryPath="AbPath")
    def getRootInstance_j1(self, categoryPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()

    def getRootInstance(self, *args):
        implementation = CategoryFactoryInterface.__dict__.get("getRootInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryFactoryInterface)(*args)
        return super(CategoryFactoryInterface, self).getRootInstance(*args)
    

    @java_hints(node="Node")
    def getRootInstanceFromNode(self, node):
        from ab.org.w3c.dom.Node import Node
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", name="str")
    def getInstance_j3_1(self, rootCategoryInterface, parentCategoryInterface, name):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", node="Node")
    def getInstance_j3_2(self, rootCategoryInterface, parentCategoryInterface, node):
        from ab.org.w3c.dom.Node import Node
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rootCategoryInterface="CategoryInterface", parentCategoryInterface="CategoryInterface", categoryPropertiesHashMap="HashMap")
    def getInstance_j3_3(self, rootCategoryInterface, parentCategoryInterface, categoryPropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()

    def getInstance(self, *args):
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or isinstance(args[2], basestring)):
            return CategoryFactoryInterface.__dict__["getInstance_j3_1"].__get__(self, CategoryFactoryInterface)(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "Node" for base in type(args[2]).__mro__)):
            return CategoryFactoryInterface.__dict__["getInstance_j3_2"].__get__(self, CategoryFactoryInterface)(*args)
        if len(args) == 3:
            return CategoryFactoryInterface.__dict__["getInstance_j3_3"].__get__(self, CategoryFactoryInterface)(*args)
        implementation = CategoryFactoryInterface.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CategoryFactoryInterface)(*args)
        return super(CategoryFactoryInterface, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.w3c.dom.Node import Node


