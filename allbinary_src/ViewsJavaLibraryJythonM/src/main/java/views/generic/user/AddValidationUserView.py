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
# package views.generic.user

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


@java_inherited_overloads
class AddValidationUserView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HttpStoreComponentView, ValidationComponentInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("user", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "user" not in vars(self): self.user = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        AddValidationUserView._java_defaults(self)
        from ab.org.allbinary.business.user.NewUserFactory import NewUserFactory
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(AddValidationUserView, self).__init__(transformInfoInterface)
        AddValidationUserView._init_fields(self)
        self.user = NewUserFactory.getInstance(transformInfoInterface)
    

    def isValid(self):
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if UserEntityFactory.getInstance().getUser(self.user.getUserName()) is not None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("User already in existance.", self, self.commonStrings.IS_VALID)
                return False
            if java_predicate(self.user, "isValid") == False:
                return False
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to validate", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            if UserEntityFactory.getInstance().getUser(self.user.getUserName()) is not None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("User already exists", self, "validationInfo()")
                stringBuffer.append("The User Name you selected is already in use.<br/>  Please select another User Name.<br />")
            if java_predicate(self.user, "isValid") == False:
                stringBuffer.append(self.user.validationInfo())
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Getting Validation Info"
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def view(self):
        from ab.views.ValidationOnlyTempUtil import ValidationOnlyTempUtil
        return ValidationOnlyTempUtil.getInstance().view(self)
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(AddValidationUserView, self), "getTransformInfoInterface")
# from org.allbinary.business.user.NewUserFactory import NewUserFactory
# from org.allbinary.business.user.UserInterface import UserInterface
# from org.allbinary.data.tables.user.UserEntityFactory import UserEntityFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from views.ValidationOnlyTempUtil import ValidationOnlyTempUtil


