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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface


class CategoryPropertiesFactory(CategoryPropertiesFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "categoryPropertiesInterface" not in vars(self): self.categoryPropertiesInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            CategoryPropertiesFactory.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            CategoryPropertiesFactory._constructor1_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            CategoryPropertiesFactory._constructor1_2(self, *args)
        else:
            CategoryPropertiesFactory._constructor1_3(self, *args)
    

    @java_hints(name="str")
    def _constructor1_1(self, name):
        from ab.org.allbinary.business.category.properties.CategoryProperties import CategoryProperties
        CategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = CategoryProperties(name)
    

    @java_hints(node="Node")
    def _constructor1_2(self, node):
        from ab.org.allbinary.business.category.properties.CategoryProperties import CategoryProperties
        from ab.org.w3c.dom.Node import Node
        CategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = CategoryProperties(node)
    

    @java_hints(categoryPropertiesHashMap="HashMap")
    def _constructor1_3(self, categoryPropertiesHashMap):
        from ab.org.allbinary.business.category.properties.CategoryProperties import CategoryProperties
        from ab.java.util.HashMap import HashMap
        CategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = CategoryProperties(categoryPropertiesHashMap)
    

    def getInstance(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return self.categoryPropertiesInterface
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return None
# from java.util.HashMap import HashMap
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


