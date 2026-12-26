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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FormTypeFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.UNK = "Unknown FormType"
        self.NULL_FORM_TYPE = FormType(StringUtil.getInstance().NULL_STRING)
        self.TEMP_HORIZONTAL_FORM = FormType("TempHorizontal")
        self.HORIZONTAL_FORM = FormType("Horizontal")
        self.VERTICAL_CENTER_FORM = FormType("Vertical")

    def __init__(self):
        FormTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FormTypeFactory.instance
    

    def getFormType(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        displayInfo = DisplayInfoSingleton.getInstance()
        formType = None
        if java_predicate(displayInfo, "isPortrait"):
            formType = self.VERTICAL_CENTER_FORM
        else:
            formType = self.HORIZONTAL_FORM
        return formType
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.graphics.form.FormType import FormType


def _FormTypeFactory_instance():
    return FormTypeFactory()

lazy_static(FormTypeFactory, "instance", _FormTypeFactory_instance)

