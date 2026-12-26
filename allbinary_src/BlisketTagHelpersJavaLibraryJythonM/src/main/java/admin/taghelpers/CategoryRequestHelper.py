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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.admin.taghelpers.ModifyTable import ModifyTable


@java_inherited_overloads
class CategoryRequestHelper(ModifyTable):
    categoryRequest = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("pageContext", None)
        vars(self).setdefault("hashMap", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("categoryLoaderInterface", None)
        vars(self).setdefault("categoryInterface", None)
        vars(self).setdefault("childCategoryInterface", None)
        vars(self).setdefault("transformInfoInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "pageContext" not in vars(self): self.pageContext = None
        if "hashMap" not in vars(self): self.hashMap = None
        if "request" not in vars(self): self.request = None
        if "categoryLoaderInterface" not in vars(self): self.categoryLoaderInterface = None
        if "categoryInterface" not in vars(self): self.categoryInterface = None
        if "childCategoryInterface" not in vars(self): self.childCategoryInterface = None
        if "transformInfoInterface" not in vars(self): self.transformInfoInterface = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        CategoryRequestHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(CategoryRequestHelper, self).__init__()
        CategoryRequestHelper._init_fields(self)
        try:
            self.request = pageContext.getRequest()
            self.pageContext = pageContext
            self.hashMap = hashMap
            self.getXmlData()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "CategoryRequestHelper()", e)
    

    def getXmlData(self):
        from ab.java.util.Map import Map
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.business.category.store.StoreCategoryFactory import StoreCategoryFactory
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            map = self.request.getParameterMap()
            categoryData = CategoryData.getInstance()
            keys = map.keySet()
            keyArray = keys.toArray()
            size = len(keyArray)
            if size > 0:
                xmlRequest = keyArray[0]
                index = 1
                while index < size and not (xmlRequest.startswith(CategoryRequestHelper.categoryRequest)):
                    xmlRequest = keyArray[index]
                    if xmlRequest.startswith(CategoryRequestHelper.categoryRequest):
                        break
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.logUtil.putF(xmlRequest, self, "getXmlData()")
                document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(xmlRequest)
                requestNode = DomSearchHelper.getNode(categoryData.REQUEST, document.getChildNodes())
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.logUtil.putF(XmlDocumentHelper.toString(document), self, "getXmlData()")
                self.setCategoryLoader(requestNode)
                parentCategoryNode = DomSearchHelper.getNode(categoryData.PARENT, requestNode.getChildNodes())
                categoryNode = DomSearchHelper.getNode(categoryData.NAME, parentCategoryNode.getChildNodes())
                self.categoryInterface = StoreCategoryFactory(self.transformInfoInterface).getRootInstanceFromNode(categoryNode)
                self.categoryInterface = self.categoryLoaderInterface.get(self.categoryInterface)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                    self.categoryInterface.log()
                    self.logUtil.putF("Loaded Parent Category", self, "getXmlData()")
                childCategoryNode = DomSearchHelper.getNodeNoThrow(categoryData.NAME, requestNode.getChildNodes())
                if childCategoryNode is not None:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                        self.logUtil.putF("Loading Child Category", self, "getXmlData()")
                    self.childCategoryInterface = StoreCategoryFactory(self.transformInfoInterface).getInstance(childCategoryNode)
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPER):
                        self.childCategoryInterface.log()
                        self.logUtil.putF("Loaded Child Category", self, "getXmlData()")
                else:
                    self.childCategoryInterface = self.categoryInterface
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getXmlData()", e)
    

    # throws Exception
    @java_hints(requestNode="Node")
    def setCategoryLoader(self, requestNode):
        from ab.org.allbinary.business.category.store.StoreCategoryFactory import StoreCategoryFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.data.tree.category.CategoryLoaderFactory import CategoryLoaderFactory
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoBasic import TransformInfoBasic
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Node import Node
        storeNameNode = DomSearchHelper.getNode(StoreFrontData.getInstance().NAME, requestNode.getChildNodes())
        if storeNameNode is not None:
            storeName = DomNodeHelper.getTextNodeValue(storeNameNode)
            if storeName is not None:
                storeFrontInterface = StoreFrontFactory.getInstance(storeName)
                self.transformInfoInterface = TransformInfoBasic(storeFrontInterface, self.hashMap, self.pageContext)
                if self.transformInfoInterface is None:
                    raise Exception("TransformInfo null")
                storeCategoryFactory = StoreCategoryFactory(self.transformInfoInterface)
                self.categoryLoaderInterface = CategoryLoaderFactory.getInstance(storeCategoryFactory)
            else:
                raise Exception("Store Name Error: " + (storeName if storeName is not None else "null"))
    

    def insert(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Added the following to the Category table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("inserting", self, "insert()")
            self.categoryLoaderInterface.insert(self.categoryInterface, self.childCategoryInterface)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "insert()")
            return success
        except Exception as e:
            error = "Failed to add item to Category"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "insert()", e)
            return error
    

    def delete(self):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "Successfully Removed " + (_js if [_js for _js in (CategoryData.getInstance().NAME,)][0] is not None else "null") + "=" + java_str(self.childCategoryInterface.getPath())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF("Deleting", self, "delete()")
            self.categoryLoaderInterface.delete(self.categoryInterface, self.childCategoryInterface)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "delete()")
            return success
        except Exception as e:
            try:
                error = "Failed to remove category: " + java_str(self.childCategoryInterface.getPath())
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                    self.logUtil.put(self.commonStrings.EXCEPTION, self, "delete()", e)
                return error
            except Exception as e2:
                error = "Failed to remove category and show the path of the failed category"
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                    self.logUtil.put(self.commonStrings.EXCEPTION, self, "delete()", e2)
                return error
    

    def viewCategory(self):
        from ab.org.allbinary.business.category.CategoryComponent import CategoryComponent
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            document = CategoryComponent(self.childCategoryInterface).toXmlDoc()
            xmlString = XmlDocumentHelper.toString(document)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(xmlString, self, "viewCategory()")
            return xmlString
        except Exception as e:
            error = "Failed to get Category"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "viewCategory()", e)
            return error
    

    def viewCategories(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = StringUtil.getInstance().EMPTY_STRING
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "viewCategories()")
            return success
        except Exception as e:
            error = "Failed to view Categories table"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "viewCategories()", e)
            return error
    

    def update(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            success = "New Item Successfully added"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGS):
                self.logUtil.putF(success, self, "update()")
            return success
        except Exception as e:
            error = "Failed to add Item"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "update()", e)
            return error
# from java.util.HashMap import HashMap
# from java.util.Map import Map
# from java.util.Set import Set
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.category.CategoryComponent import CategoryComponent
# from org.allbinary.business.category.CategoryData import CategoryData
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.business.category.store.StoreCategoryFactory import StoreCategoryFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.data.tree.category.CategoryLoaderFactory import CategoryLoaderFactory
# from org.allbinary.data.tree.category.CategoryLoaderInterface import CategoryLoaderInterface
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoBasic import TransformInfoBasic
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _CategoryRequestHelper_categoryRequest():
    from ab.org.allbinary.business.category.CategoryData import CategoryData
    from ab.org.allbinary.logic.string.StringMaker import StringMaker
    return unicode(StringMaker().append("<").append(CategoryData.getInstance().REQUEST).append(">"))

lazy_static(CategoryRequestHelper, "categoryRequest", _CategoryRequestHelper_categoryRequest)

