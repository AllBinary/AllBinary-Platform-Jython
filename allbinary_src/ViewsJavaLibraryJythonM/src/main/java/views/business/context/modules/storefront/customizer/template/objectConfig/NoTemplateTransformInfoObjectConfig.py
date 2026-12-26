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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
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
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        NoTemplateTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(NoTemplateTransformInfoObjectConfig, self).__init__(transformInfoInterface)
        NoTemplateTransformInfoObjectConfig._init_fields(self)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", document="Document")
    def _constructor2(self, transformInfoInterface, document):
        NoTemplateTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        super(NoTemplateTransformInfoObjectConfig, self).__init__(transformInfoInterface, document)
        NoTemplateTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    @java_hints(transformInfoInterface="TransformInfoInterface", name="str", type_="str")
    def _constructor3(self, transformInfoInterface, name, type_):
        NoTemplateTransformInfoObjectConfig._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(NoTemplateTransformInfoObjectConfig, self).__init__(transformInfoInterface, name, type_)
        NoTemplateTransformInfoObjectConfig._init_fields(self)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    # throws Exception
    @java_hints(objectConfigDocument="Document")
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
            self.logUtil.putF("Initial ObjectConfig: " + (docString if docString is not None else "null"), self, "generate()")
        storeName = self.getTransformInfoInterface().getStoreName()
        viewName = self.getTransformInfoInterface().getName()
        hashMap = StdUtil.getInstance().createHashMap()
        VARKEY = TransformInfoObjectConfigData.getInstance().VARKEY
        hashMap.put((VARKEY if VARKEY is not None else "null") + (_js if [_js for _js in (StoreFrontData.getInstance().NAME,)][0] is not None else "null"), storeName)
        hashMap.put((VARKEY if VARKEY is not None else "null") + (_js if [_js for _js in (TransformInfoData.getInstance().OWNER,)][0] is not None else "null"), viewName)
        pageName = TransformTemplateCustomizerUtil.getInstance().getPageNameHack(self.getTransformInfoInterface().getName(), self.getTransformInfoInterface().getStoreName())
        hashMap.put((VARKEY if VARKEY is not None else "null") + (_js if [_js for _js in (TransformInfoData.getInstance().PARTIAL,)][0] is not None else "null"), pageName)
        replace = Replace(hashMap)
        newObjectConfigDocument = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(replace.all(docString))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Final ObjectConfig: " + (_js if [_js for _js in (XmlDocumentHelper.toString(newObjectConfigDocument),)][0] is not None else "null"), self, "generate()")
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


