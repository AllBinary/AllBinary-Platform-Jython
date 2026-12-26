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
# II
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.transform.template.customizer.includes.meta

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.Validation import Validation


@java_inherited_overloads
class MetasValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("storeFrontInterface", None)
        vars(self).setdefault("metaValidationVector", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "metaValidationVector" not in vars(self): self.metaValidationVector = None

    def __init__(self, *args):
        if len(args) == 1:
            MetasValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            MetasValidation._constructor1_1(self, *args)
        else:
            MetasValidation._constructor1_2(self, *args)
    

    @java_hints(storeName="str")
    def _constructor1_1(self, storeName):
        MetasValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.template.customizer.includes.meta.MetaValidation import MetaValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.includes.meta.MetaValidation import MetaValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.includes.meta.MetaValidation import MetaValidation
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory import HtmlMetaAttributeDataFactory
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeValuesData import HtmlMetaAttributeValuesData
        super(MetasValidation, self).__init__()
        MetasValidation._init_fields(self)
        self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
        self.metaValidationVector = BasicArrayListD()
        contentValue = (_js if [_js for _js in (self.storeFrontInterface.getName(),)][0] is not None else "null") + " E-Commerce Site"
        keywordsMetaValidation = MetaValidation(HtmlMetaAttributeDataFactory.getInstance().NAME, "Keywords", HtmlMetaAttributeValuesData.getInstance().KEYWORDS, contentValue)
        abstractMetaValidation = MetaValidation(HtmlMetaAttributeDataFactory.getInstance().NAME, "Abstract", HtmlMetaAttributeValuesData.getInstance().ABSTRACT, contentValue)
        descriptionMetaValidation = MetaValidation(HtmlMetaAttributeDataFactory.getInstance().NAME, "Description", HtmlMetaAttributeValuesData.getInstance().DESCRIPTION, contentValue)
        self.metaValidationVector.add(keywordsMetaValidation)
        self.metaValidationVector.add(abstractMetaValidation)
        self.metaValidationVector.add(descriptionMetaValidation)
    

    @java_hints(document="Document")
    def _constructor1_2(self, document):
        MetasValidation._java_defaults(self)
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.w3c.dom.Document import Document
        super(MetasValidation, self).__init__()
        MetasValidation._init_fields(self)
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
            return valid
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
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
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
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetasData import HtmlMetasData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(HtmlMetasData.getInstance().NAME)
        metaArray = self.metaValidationVector.toArrayType([None] * (self.metaValidationVector.size()))
        size = len(metaArray)
        for i in range(0, size):
            metaValidation = metaArray[i]
            node.appendChild(metaValidation.toXmlNode(document))
        return node
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory import HtmlMetaAttributeDataFactory
# from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeValuesData import HtmlMetaAttributeValuesData
# from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetasData import HtmlMetasData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


