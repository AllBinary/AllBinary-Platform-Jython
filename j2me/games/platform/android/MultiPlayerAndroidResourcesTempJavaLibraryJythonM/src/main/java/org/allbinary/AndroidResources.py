# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidResources(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.testgamedemo.R import R
        self.drawable = R.drawable()
        self.id = R.id()
        self.layout = R.layout()
        self.raw = R.raw()
        self.string = R.string()

    def __init__(self):
        AndroidResources._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AndroidResources.instance
# from org.allbinary.game.testgamedemo.R import R


def _AndroidResources_instance():
    return AndroidResources()

lazy_static(AndroidResources, "instance", _AndroidResources_instance)

