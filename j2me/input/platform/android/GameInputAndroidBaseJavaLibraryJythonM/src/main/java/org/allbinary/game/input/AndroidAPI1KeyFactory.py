# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.AndroidKeyFactory import AndroidKeyFactory


@java_inherited_overloads
class AndroidAPI1KeyFactory(AndroidKeyFactory):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if AndroidAPI1KeyFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            AndroidAPI1KeyFactory.instance = AndroidAPI1KeyFactory()
        return AndroidAPI1KeyFactory.instance
    

    def __init__(self):
        super(AndroidAPI1KeyFactory, self).__init__()
# from org.allbinary.logic.NullUtil import NullUtil


def _AndroidAPI1KeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(AndroidAPI1KeyFactory, "instance", _AndroidAPI1KeyFactory_instance)

