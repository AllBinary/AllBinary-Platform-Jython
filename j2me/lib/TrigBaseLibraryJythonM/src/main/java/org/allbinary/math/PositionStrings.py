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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PositionStrings(object):
    instance = None

    def _init_fields(self):
        self.X = "x"
        self.Y = "y"
        self.X_LABEL = "x: "
        self.Y_LABEL = "y: "
        self.Z_LABEL = "z: "
        self.DX_LABEL = "dx: "
        self.DY_LABEL = "dy: "
        self.DZ_LABEL = "dz: "

    def __init__(self):
        PositionStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return PositionStrings.instance
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsProperty import JsProperty


def _PositionStrings_instance():
    return PositionStrings()

lazy_static(PositionStrings, "instance", _PositionStrings_instance)

