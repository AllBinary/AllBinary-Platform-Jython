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
# package org.allbinary.logic.visual.theme

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
from ab.org.allbinary.logic.visual.transform.info.CompositeTransformInfoInterface import CompositeTransformInfoInterface
from ab.org.allbinary.logic.visual.theme.ThemeInterface import ThemeInterface


class ThemeValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ThemeInterface, ValidationInterface, DomNodeInterface, CompositeTransformInfoInterface))

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
        if "styleValidationInterface" not in vars(self): self.styleValidationInterface = None
        if "themeName" not in vars(self): self.themeName = None
        if "themePreviewImageName" not in vars(self): self.themePreviewImageName = None
        if "webAppAbPath" not in vars(self): self.webAppAbPath = None
        if "categoryAbPath" not in vars(self): self.categoryAbPath = None
        if "fileAbPath" not in vars(self): self.fileAbPath = None

    def __init__(self, *args):
        if len(args) == 3:
            ThemeValidation._constructor3(self, *args)
        elif len(args) == 2:
            ThemeValidation.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "HashMap" for base in type(args[1]).__mro__)):
            ThemeValidation._constructor2_1(self, *args)
        else:
            ThemeValidation._constructor2_2(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", cssStyleValidation="CssStyleValidation", categoryThemePath="str")
    def _constructor3(self, transformInfoInterface, cssStyleValidation, categoryThemePath):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.io.path.PathUtil import PathUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.template.customizer.includes.style.css.template.retail.CssStyleValidation import CssStyleValidation
        ThemeValidation._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        pathData = AbPathData.getInstance()
        pathUtil = PathUtil.getInstance()
        self.categoryAbPath = pathUtil.removeNameFromPath(categoryThemePath)
        self.themeName = pathData.getNameFromPath(categoryThemePath)
        self.styleValidationInterface = cssStyleValidation
        self.init()
    

    @java_hints(transformInfoInterface="TransformInfoInterface", hashMap="HashMap")
    def _constructor2_1(self, transformInfoInterface, hashMap):
        from ab.org.allbinary.logic.visual.theme.ThemeData import ThemeData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.io.path.PathUtil import PathUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        ThemeValidation._init_fields(self)
        self.transformInfoInterface = transformInfoInterface
        categoryThemeAbPath = AbPath(hashMap.get(ThemeData.getInstance().PATH), StringUtil.getInstance().EMPTY_STRING)
        pathData = AbPathData.getInstance()
        pathUtil = PathUtil.getInstance()
        self.categoryAbPath = pathUtil.removeNameFromPath(unicode(categoryThemeAbPath))
        self.themeName = pathData.getNameFromPath(unicode(categoryThemeAbPath))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("CategoryThemePath: ")
            stringBuffer.append(unicode(categoryThemeAbPath))
            stringBuffer.append(" & CategoryPath: ")
            stringBuffer.append(unicode(self.categoryAbPath))
            stringBuffer.append(" & ThemeName: ")
            stringBuffer.append(self.themeName)
            self.logUtil.putF("Http Request Constructor", self, unicode(stringBuffer))
        self.init()
    

    @java_hints(storeThemeCategoryInterface="StoreThemeCategoryInterface", node="Node")
    def _constructor2_2(self, storeThemeCategoryInterface, node):
        from ab.org.allbinary.logic.visual.theme.ThemeData import ThemeData
        from ab.org.allbinary.logic.visual.theme.ThemeData import ThemeData
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategoryInterface import StoreThemeCategoryInterface
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        ThemeValidation._init_fields(self)
        self.transformInfoInterface = storeThemeCategoryInterface.getTransformInfoInterface()
        self.categoryAbPath = storeThemeCategoryInterface.getPath()
        themeNameNode = DomSearchHelper.getNode(ThemeData.getInstance().NAME, node.getChildNodes())
        valueNode = DomSearchHelper.getNode(DomData.VALUE, themeNameNode.getChildNodes())
        self.themeName = DomNodeHelper.getTextNodeValue(valueNode)
        previewImageNameNode = DomSearchHelper.getNode(ThemeData.getInstance().PREVIEW_IMAGE_NAME, node.getChildNodes())
        previewImageNameValueNode = DomSearchHelper.getNode(DomData.VALUE, previewImageNameNode.getChildNodes())
        self.themePreviewImageName = DomNodeHelper.getTextNodeValue(previewImageNameValueNode)
        self.webAppAbPath = storeThemeCategoryInterface.getWebAppPath()
        self.init(storeThemeCategoryInterface)
    

    # throws Exception
    def init_j0(self):
        from ab.org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategoryFactory import StoreThemeCategoryFactory
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategoryInterface import StoreThemeCategoryInterface
        from ab.org.allbinary.data.tree.category.CategoryLoaderFactory import CategoryLoaderFactory
        from ab.org.allbinary.data.tree.category.CategoryLoaderInterface import CategoryLoaderInterface
        categoryFactoryInterface = StoreThemeCategoryFactory(self.getTransformInfoInterface())
        categoryLoaderInterface = CategoryLoaderFactory.getInstance(categoryFactoryInterface)
        rootStoreThemeCategoryInterface = categoryFactoryInterface.getRootInstance()
        self.init(rootStoreThemeCategoryInterface)
    

    # throws Exception
    @java_hints(storeThemeCategoryInterface="StoreThemeCategoryInterface")
    def init_j1(self, storeThemeCategoryInterface):
        from ab.org.allbinary.business.category.store.theme.StoreThemeCategoryInterface import StoreThemeCategoryInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.fileAbPath = AbPath((_js if [_js for _js in (unicode(storeThemeCategoryInterface.getRootFilePath()),)][0] is not None else "null") + (_js if [_js for _js in (unicode(self.categoryAbPath),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
        self.webAppAbPath = storeThemeCategoryInterface.getWebAppPath()

    def init(self, *args):
        implementation = ThemeValidation.__dict__.get("init_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ThemeValidation)(*args)
        return super(ThemeValidation, self).init(*args)
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return self.transformInfoInterface
    

    def getName(self):
        return self.themeName
    

    def getPreviewImageName(self):
        return self.themePreviewImageName
    

    def getPreviewImagePath(self):
        return (_js if [_js for _js in (unicode(self.webAppAbPath),)][0] is not None else "null") + (_js if [_js for _js in (unicode(self.categoryAbPath),)][0] is not None else "null")
    

    def getPath(self):
        return unicode(self.categoryAbPath)
    

    # throws Exception
    def getCssStyleValidation(self):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.visual.transform.template.customizer.includes.style.css.template.retail.CssStyleValidation import CssStyleValidation
        from ab.org.w3c.dom.Document import Document
        if self.styleValidationInterface is None:
            cssStyleFileAbPath = AbPath(unicode(self.fileAbPath), (self.themeName if self.themeName is not None else "null") + (_js if [_js for _js in (AbPathData.getInstance().EXTENSION_SEP,)][0] is not None else "null") + (_js if [_js for _js in (CategoryData.getInstance().UNCRYPTED_EXTENSION,)][0] is not None else "null"))
            cryptFileReader = CryptFileReader(CategoryData.getInstance().UNCRYPTED_EXTENSION, CategoryData.getInstance().ENCRYPTED_EXTENSION)
            document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(cryptFileReader.get(cssStyleFileAbPath))
            self.styleValidationInterface = CssStyleValidation(document)
        return self.styleValidationInterface
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            isValid = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.IS_VALID)
            if not (StringValidationUtil.getInstance().isValidRequired(unicode(self.categoryAbPath), AbSqlData.MINSTRING, AbSqlData.MAXSTRING)):
                isValid = False
            if not (StringValidationUtil.getInstance().isValidRequired(self.themeName, AbSqlData.MINSTRING, AbSqlData.MAXSTRING)):
                isValid = False
            if not (java_predicate(self.getCssStyleValidation(), "isValid")):
                isValid = False
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("End: " + java_str(isValid), self, self.commonStrings.IS_VALID)
            return isValid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate form", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            stringBuffer.append("Theme Validation Error")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Validating Form"
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def getKey(self):
        return self.getName()
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        vector = BasicArrayListD()
        vector.add(self.getName())
        vector.add(self.getPath())
        vector.add(self.getPreviewImageName())
        vector.add(self.getPreviewImagePath())
        return vector
    

    def toHashMap(self):
        from ab.org.allbinary.logic.visual.theme.ThemeData import ThemeData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        themeData = ThemeData.getInstance()
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(themeData.NAME, self.getName())
        hashMap.put(themeData.PATH, self.getPath())
        hashMap.put(themeData.PREVIEW_IMAGE_NAME, self.getPreviewImageName())
        hashMap.put(themeData.PREVIEW_IMAGE_PATH, self.getPreviewImagePath())
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.theme.ThemeData import ThemeData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, ThemeData.getInstance().NAME, self.toHashMap())
        domNodeInterface = self.getCssStyleValidation()
        node.appendChild(domNodeInterface.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
# from org.allbinary.business.category.store.theme.StoreThemeCategoryFactory import StoreThemeCategoryFactory
# from org.allbinary.business.category.store.theme.StoreThemeCategoryInterface import StoreThemeCategoryInterface
# from org.allbinary.data.tree.category.CategoryLoaderFactory import CategoryLoaderFactory
# from org.allbinary.data.tree.category.CategoryLoaderInterface import CategoryLoaderInterface
# from org.allbinary.data.tree.dom.DomData import DomData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.io.path.PathUtil import PathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.template.customizer.includes.style.css.template.retail.CssStyleValidation import CssStyleValidation
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


