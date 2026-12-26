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
# package org.allbinary.logic.io

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputOutputTypeData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "INPUT_OUTPUT_TYPE_NAME"
        self.FILE = "INPUT_OUTPUT_TYPE_FILE"
        self.RESPONSE = "INPUT_OUTPUT_TYPE_RESPONSE"
        self.DB = "INPUT_OUTPUT_TYPE_DB"
        self.JSP = "jsp"
        self.JSP_FRAGMENT = "jspf"
        self.PHP = "php"
        self.ASP = "asp"
        self.PL = "pl"
        self.DEFAULT = self.JSP
        self.DEFAULT_FRAGMENT = self.JSP_FRAGMENT
    

    @staticmethod
    def getInstance():
        return InputOutputTypeData.instance
    

    def __init__(self):
        InputOutputTypeData._init_fields(self)


def _InputOutputTypeData_instance():
    return InputOutputTypeData()

lazy_static(InputOutputTypeData, "instance", _InputOutputTypeData_instance)

