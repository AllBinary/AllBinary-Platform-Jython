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
# package org.allbinary.string

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommonLabels(object):
    instance = None

    def _init_fields(self):
        self.WIDTH_LABEL = " Width: "
        self.HEIGHT_LABEL = " Height: "
        self.END_LABEL = "End: "
        self.TOTAL_LABEL = "Total: "
        self.INDEX_LABEL = "index: "
        self.START_LABEL = "Start: "
        self.COMMAND_LABEL = "Command: "
        self.NAME_LABEL = "Name: "
        self.START = self.START_LABEL
        self.ELAPSED = " Elapsed: "
        self.CURRENT = " Current: "
        self.NEXT = "Next"
        self.ITEM_LABEL = "Item: "
        self.RESULT_ = "Result: "
        self.COLON_SEP = ": "

    def __init__(self):
        CommonLabels._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return CommonLabels.instance
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty


def _CommonLabels_instance():
    return CommonLabels()

lazy_static(CommonLabels, "instance", _CommonLabels_instance)

