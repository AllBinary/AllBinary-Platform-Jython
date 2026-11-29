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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.business.context.AbContext import AbContext
from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface


#Hack class should not exist
@java_inherited_overloads
class TransformInfoBasic(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AbContext, TransformInfoHttpInterface))
    def _java_defaults(self):
        vars(self).setdefault("storeFrontInterface", None)

    def _init_fields(self):
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
    

    def __init__(self, storeFrontInterface, propertiesHashMap, pageContext):
        TransformInfoBasic._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        super(TransformInfoBasic, self).__init__(propertiesHashMap, pageContext)
        TransformInfoBasic._init_fields(self)
        self.storeFrontInterface = storeFrontInterface
    

    def getStoreName(self):
        return self.storeFrontInterface.getName()
    

    def log(self):
        return self.commonStrings.NOT_IMPLEMENTED
    

    def override(self, hashMap):
        from ab.java.util.HashMap import HashMap
        pass
    

    def getName(self):
        return None
    

    def getObjectFile(self):
        return None
    

    def getObject(self):
        return None
    

    def getObjectConfigInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        return None
    

    def setObjectConfigInterface(self, transformInfoObjectConfigInterface):
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        pass
    

    def getTemplateFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return None
    

    def getTemplateFile(self):
        return None
    

    def getTemplate(self):
        return None
    

    def getDataFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return None
    

    def getDataFile(self):
        return None
    

    # throws Exception
    def getDataDocument(self):
        from ab.org.w3c.dom.Document import Document
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def setName(self, value):
        pass
    

    def setStoreName(self, value):
        pass
    

    def setObjectFile(self, value):
        pass
    

    def setObject(self, anyType):
        pass
    

    def setObjectConfigFile(self, value):
        pass
    

    def setTemplateFile(self, value):
        pass
    

    def setTemplate(self, value):
        pass
    

    def setDataFile(self, value):
        pass
    

    def setData(self, value):
        pass
    

    def setChild(self):
        pass
    

    def isChild(self):
        return True
    

    def getImportUriPath(self):
        return None
    

    def setImportUriPath(self, importUriPath):
        pass
    

    # throws Exception
    def getKey(self):
        return None
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return None
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        return None
    

    def getWeblisketSession(self):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        return java_super_call(super(TransformInfoBasic, self), "getWeblisketSession")
    

    def getPageContext(self):
        return java_super_call(super(TransformInfoBasic, self), "getPageContext")
    

    def getPropertiesHashMap(self):
        from ab.java.util.HashMap import HashMap
        return java_super_call(super(TransformInfoBasic, self), "getPropertiesHashMap")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


