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
# package views.business.context.modules.storefront.customizer.template.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfig import TransformInfoObjectConfig


@java_inherited_overloads
class NoTemplateTransformInfoObjectConfig(TransformInfoObjectConfig):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self, *args):
        if len(args) == 1:
            NoTemplateTransformInfoObjectConfig._constructor1(self, *args)
        elif len(args) == 2:
            NoTemplateTransformInfoObjectConfig._constructor2(self, *args)
        elif len(args) == 3:
            NoTemplateTransformInfoObjectConfig._constructor3(self, *args)
    

    def _constructor1(self, transformInfoInterface):
        NoTemplateTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(NoTemplateTransformInfoObjectConfig, self).__init__(transformInfoInterface)
        NoTemplateTransformInfoObjectConfig._init_fields(self)
    

    def _constructor2(self, transformInfoInterface, document):
        NoTemplateTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        super(NoTemplateTransformInfoObjectConfig, self).__init__(transformInfoInterface, document)
        NoTemplateTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    def _constructor3(self, transformInfoInterface, name, type_):
        NoTemplateTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(NoTemplateTransformInfoObjectConfig, self).__init__(transformInfoInterface, name, type_)
        NoTemplateTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    # throws Exception
    def generate(self, objectConfigDocument):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.allbinary.logic.visual.transform.template.util.TransformTemplateCustomizerUtil import TransformTemplateCustomizerUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        docString = XmlDocumentHelper.toString(objectConfigDocument)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Initial ObjectConfig: " + docString, self, "generate()")
        storeName = self.getTransformInfoInterface().getStoreName()
        viewName = self.getTransformInfoInterface().getName()
        hashMap = StdUtil.getInstance().createHashMap()
        VARKEY = TransformInfoObjectConfigData.getInstance().VARKEY
        hashMap.put(VARKEY + unicode(StoreFrontData.getInstance().NAME), storeName)
        hashMap.put(VARKEY + unicode(TransformInfoData.getInstance().OWNER), viewName)
        pageName = TransformTemplateCustomizerUtil.getInstance().getPageNameHack(self.getTransformInfoInterface().getName(), self.getTransformInfoInterface().getStoreName())
        hashMap.put(VARKEY + unicode(TransformInfoData.getInstance().PARTIAL), pageName)
        replace = Replace(hashMap)
        newObjectConfigDocument = DomDocumentHelper.create(replace.all(docString))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Final ObjectConfig: " + XmlDocumentHelper.toString(newObjectConfigDocument), self, "generate()")
        return newObjectConfigDocument
# from java.util.HashMap import HashMap
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
# from org.allbinary.logic.visual.transform.template.util.TransformTemplateCustomizerUtil import TransformTemplateCustomizerUtil
# from org.w3c.dom.Document import Document
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


