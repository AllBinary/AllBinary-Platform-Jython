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
# package views.admin.storefront

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.admin.storefront.StoreFrontComponent import StoreFrontComponent


@java_inherited_overloads
class DeleteValidationStoreFrontView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(StoreFrontComponent, ValidationComponentInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        DeleteValidationStoreFrontView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(DeleteValidationStoreFrontView, self).__init__(transformInfoInterface)
        DeleteValidationStoreFrontView._init_fields(self)
    

    def isValid(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
            if java_predicate(self.newStoreFrontInterface, "isNameValid") == False:
                valid = False
            if StoreFrontFactory.getInstance(self.newStoreFrontInterface.getName()) is None:
                valid = False
            self.newStoreFrontInterface = StoreFrontFactory.getInstance(self.newStoreFrontInterface.getName())
            return valid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to validate form", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            if java_predicate(self.newStoreFrontInterface, "isNameValid") == False:
                stringBuffer.append(self.newStoreFrontInterface.nameValidationInfo())
            if StoreFrontFactory.getInstance(self.newStoreFrontInterface.getName()) is None:
                stringBuffer.append(java_str(self.newStoreFrontInterface) + " does not exist.<br>")
            return "Unkown Error"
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
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(DeleteValidationStoreFrontView, self), "getTransformInfoInterface")
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


