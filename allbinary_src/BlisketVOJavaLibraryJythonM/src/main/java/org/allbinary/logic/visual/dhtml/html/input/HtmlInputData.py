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
# package org.allbinary.logic.visual.dhtml.html.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HtmlInputData(object):
    instance = None

    def _init_fields(self):
        self.TEXT = "text"
        self.RADIO = "radio"
        self.CHECKBOX = "checkbox"
        self.HIDDEN = "hidden"
        self.IMAGE = "image"
        self.PASSWORD = "password"
        self.RESET = "reset"
        self.SUBMIT = "submit"
        self.TYPES = [self.TEXT, self.RADIO, self.CHECKBOX, self.HIDDEN, self.IMAGE, self.PASSWORD, self.RADIO, self.RESET, self.SUBMIT]

    def __init__(self):
        HtmlInputData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return HtmlInputData.instance


def _HtmlInputData_instance():
    return HtmlInputData()

lazy_static(HtmlInputData, "instance", _HtmlInputData_instance)

