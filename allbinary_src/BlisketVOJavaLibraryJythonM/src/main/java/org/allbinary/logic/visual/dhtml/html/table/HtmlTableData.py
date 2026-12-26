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
# package org.allbinary.logic.visual.dhtml.html.table

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HtmlTableData(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.LEFT = CommonStrings.getInstance().LEFT
        self.RIGHT = CommonStrings.getInstance().RIGHT
        self.NONE = "none"
        self.TOP = "top"
        self.BOTTOM = "bottom"
        self.TOPBOT = "topbot"
        self.SIDES = "sides"
        self.ALL = "all"
        self.BORDERED = "border"
        self.BASIC = "basic"
        self.ROWS = "rows"
        self.FRAMES = [self.NONE, self.TOP, self.BOTTOM, self.TOPBOT, self.SIDES, self.ALL, self.BORDERED]

    def __init__(self):
        HtmlTableData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return HtmlTableData.instance
# from org.allbinary.string.CommonStrings import CommonStrings


def _HtmlTableData_instance():
    return HtmlTableData()

lazy_static(HtmlTableData, "instance", _HtmlTableData_instance)

