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
# package org.allbinary.business.category.properties.root.store

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.category.properties.CategoryPropertiesInterface import CategoryPropertiesInterface
from ab.org.allbinary.business.category.properties.root.RootCategoryPropertiesInterface import RootCategoryPropertiesInterface


class RootStoreCategoryProperties(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RootCategoryPropertiesInterface, CategoryPropertiesInterface))

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        self.logUtil = LogUtil.getInstance()
        self.pathData = AbPathData.getInstance()
        if "fileAbPath" not in vars(self): self.fileAbPath = None
        if "abPath" not in vars(self): self.abPath = None
        if "category" not in vars(self): self.category = None
        if "isRealRoot_field" not in vars(self): self.isRealRoot_field = False
        if "webAppAbPath" not in vars(self): self.webAppAbPath = None
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            RootStoreCategoryProperties._constructor1(self, *args)
        elif len(args) == 2:
            RootStoreCategoryProperties.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbPath" for base in type(args[1]).__mro__)):
            RootStoreCategoryProperties._constructor2_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "Node" for base in type(args[1]).__mro__)):
            RootStoreCategoryProperties._constructor2_2(self, *args)
        else:
            RootStoreCategoryProperties._constructor2_3(self, *args)
    

    def _constructor1(self, transformInfoInterface):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        RootStoreCategoryProperties._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.abPath = AbPath.createAbPath()
        self.category = CategoryData.getInstance().ROOTCATEGORY
        self.isRealRoot_field = True
        self.initPath()
        self.log()
    

    def _constructor2_1(self, transformInfoInterface, categoryAbPath):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        RootStoreCategoryProperties._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        self.abPath = categoryAbPath
        self.category = self.pathData.getNameFromPath(unicode(categoryAbPath))
        if StringValidationUtil.getInstance().isEmpty(self.category):
            self.isRealRoot_field = True
            self.category = CategoryData.getInstance().ROOTCATEGORY
        self.initPath()
        self.log()
    

    def _constructor2_2(self, transformInfoInterface, node):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryUtil import CategoryUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Node import Node
        RootStoreCategoryProperties._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        categoryPath = CategoryUtil.getNameFromNode(node)
        self.abPath = AbPath(categoryPath, StringUtil.getInstance().EMPTY_STRING)
        self.category = self.pathData.getNameFromPath(categoryPath)
        if StringValidationUtil.getInstance().isEmpty(self.category):
            self.isRealRoot_field = True
            self.category = CategoryData.getInstance().ROOTCATEGORY
        self.initPath()
        self.log()
    

    def _constructor2_3(self, transformInfoInterface, categoryPropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        RootStoreCategoryProperties._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        categoryPath = unicode(categoryPropertiesHashMap.get(CategoryData.getInstance().NAME))
        self.abPath = AbPath(categoryPath, StringUtil.getInstance().EMPTY_STRING)
        self.category = self.pathData.getNameFromPath(categoryPath)
        if StringValidationUtil.getInstance().isEmpty(self.category):
            self.isRealRoot_field = True
            self.category = CategoryData.getInstance().ROOTCATEGORY
        self.initPath()
        self.log()
    

    # throws Exception
    def initPath(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        transformInfoHttpStoreInterface = self.transformInfoInterface
        storeFrontInterface = StoreFrontFactory.getInstance(transformInfoHttpStoreInterface.getStoreName())
        postPath = storeFrontInterface.getCurrentHostNamePath() + storeFrontInterface.getCategoryPath()
        httpServletRequest = transformInfoHttpStoreInterface.getPageContext().getRequest()
        self.webAppAbPath = AbPath(unicode(httpServletRequest.getContextPath()) + postPath, StringUtil.getInstance().EMPTY_STRING)
        self.setRootFilePath(AbPath(unicode(URLGLOBALS.getMainPath()) + postPath, StringUtil.getInstance().EMPTY_STRING))
    

    def isRealRoot(self):
        return self.isRealRoot_field
    

    def isRoot(self):
        return True
    

    def getKey(self):
        return self.getValue()
    

    def setPath(self, path):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        self.abPath = path
    

    def setRootFilePath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        self.fileAbPath = value
    

    def getRootFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.fileAbPath
    

    def getValue(self):
        return self.category
    

    # throws Exception
    def getWebAppPath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.webAppAbPath
    

    def getPath(self, categoryHierarchyInterface):
        from ab.org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.abPath
    

    def getFileName(self):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        return self.getValue() + AbPathData.getInstance().EXTENSION_SEP + CategoryData.getInstance().UNCRYPTED_EXTENSION
    

    def setValue(self, value):
        self.category = value
    

    def isValid(self):
        return True
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        categoryHashMap = StdUtil.getInstance().createHashMap()
        categoryHashMap.put(CategoryData.getInstance().NAME, self.getValue())
        return categoryHashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        categoryVector = BasicArrayListD()
        categoryVector.add(self.getValue())
        return categoryVector
    

    # throws Exception
    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    # throws Exception
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def validationInfo(self):
        return None
    

    def log(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF(unicode(StringMaker().append("filePath = ").append(unicode(self.fileAbPath)).append("\npath = ").append(unicode(self.abPath)).append("\ncategory = ").append(self.category)), self, "log()")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryUtil import CategoryUtil
# from org.allbinary.business.category.hierarchy.CategoryHierarchyInterface import CategoryHierarchyInterface
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


