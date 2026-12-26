# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ActivityFractureControllerUtilFactory(object):
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.game.input.AndroidAPI12KeyFactory import AndroidAPI12KeyFactory
        from ab.org.allbinary.game.input.AndroidAPI9KeyFactory import AndroidAPI9KeyFactory
        from ab.org.allbinary.game.input.AndroidAPI1KeyFactory import AndroidAPI1KeyFactory
        from ab.org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        SDK_VERSION = AndroidInfoFactory.getInstance().getVersion()
        if SDK_VERSION <= 8:
            return AndroidAPI1KeyFactory.getInstance()
        elif SDK_VERSION <= 11:
            return AndroidAPI9KeyFactory.getInstance()
        else:
            return AndroidAPI12KeyFactory.getAPI12Instance()
# from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory


