# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScreenInfo(object):
    instance = None

    def _init_fields(self):
        self.SMALL_WIDTH = 320
        self.SMALL_HEIGHT = 240
        self.MEDIUM_WIDTH = 800
        self.MEDIUM_HEIGHT = 600

    def __init__(self):
        ScreenInfo._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ScreenInfo.instance


def _ScreenInfo_instance():
    return ScreenInfo()

lazy_static(ScreenInfo, "instance", _ScreenInfo_instance)

