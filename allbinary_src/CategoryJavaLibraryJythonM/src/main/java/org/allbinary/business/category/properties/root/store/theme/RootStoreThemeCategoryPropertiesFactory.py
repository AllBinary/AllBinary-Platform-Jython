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
# package org.allbinary.business.category.properties.root.store.theme

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.category.properties.CategoryPropertiesFactoryInterface import CategoryPropertiesFactoryInterface


class RootStoreThemeCategoryPropertiesFactory(CategoryPropertiesFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "categoryPropertiesInterface" not in vars(self): self.categoryPropertiesInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            RootStoreThemeCategoryPropertiesFactory._constructor1(self, *args)
        elif len(args) == 2:
            RootStoreThemeCategoryPropertiesFactory.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbPath" for base in type(args[1]).__mro__)):
            RootStoreThemeCategoryPropertiesFactory._constructor2_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "Node" for base in type(args[1]).__mro__)):
            RootStoreThemeCategoryPropertiesFactory._constructor2_2(self, *args)
        else:
            RootStoreThemeCategoryPropertiesFactory._constructor2_3(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryProperties import RootStoreThemeCategoryProperties
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        RootStoreThemeCategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = RootStoreThemeCategoryProperties(transformInfoInterface)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", abPath="AbPath")
    def _constructor2_1(self, transformInfoInterface, abPath):
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryProperties import RootStoreThemeCategoryProperties
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        RootStoreThemeCategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = RootStoreThemeCategoryProperties(transformInfoInterface, abPath)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", node="Node")
    def _constructor2_2(self, transformInfoInterface, node):
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryProperties import RootStoreThemeCategoryProperties
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Node import Node
        RootStoreThemeCategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = RootStoreThemeCategoryProperties(transformInfoInterface, node)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", categoryPropertiesHashMap="HashMap")
    def _constructor2_3(self, transformInfoInterface, categoryPropertiesHashMap):
        from ab.org.allbinary.business.category.properties.root.store.theme.RootStoreThemeCategoryProperties import RootStoreThemeCategoryProperties
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        RootStoreThemeCategoryPropertiesFactory._init_fields(self)
        self.categoryPropertiesInterface = RootStoreThemeCategoryProperties(transformInfoInterface, categoryPropertiesHashMap)
    

    def getInstance(self):
        from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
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
# from org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


