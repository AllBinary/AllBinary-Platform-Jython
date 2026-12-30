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
# package org.allbinary.graphics.form.item.validation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.visitor.Visitor import Visitor


@java_inherited_overloads
class TextItemUserIdentifierVisitor(Visitor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        TextItemUserIdentifierVisitor._java_defaults(self)
        super(TextItemUserIdentifierVisitor, self).__init__()
        TextItemUserIdentifierVisitor._init_fields(self)
    

    @java_hints(anyType="object")
    def visit(self, anyType):
        from ab.org.allbinary.game.input.TextNotificationUtil import TextNotificationUtil
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        value = anyType
        if len(value) < 2:
            charValue = value[0]
            stringValidationUtil = StringValidationUtil.getInstance()
            if stringValidationUtil.isNumber(value):
                return BooleanFactory.getInstance().TRUE
            elif self.isLetter(charValue):
                return BooleanFactory.getInstance().TRUE
            else:
                try:
                    TextNotificationUtil.getInstance().fireError("Only Letters & Numbers Allowed")
                except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                    commonStrings = CommonStrings.getInstance()
                    self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.VISIT, e)
                return BooleanFactory.getInstance().FALSE
        else:
            return BooleanFactory.getInstance().FALSE
    

    @java_hints(charValue="str")
    def isLetter(self, charValue):
        value = ord(charValue)
        return (value > 64 and value < 91) or (value > 96 and value < 123)
# from org.allbinary.game.input.TextNotificationUtil import TextNotificationUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings


