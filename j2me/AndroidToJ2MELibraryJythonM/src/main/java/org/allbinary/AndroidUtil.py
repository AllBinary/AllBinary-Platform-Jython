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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidUtil(object):
    NULL_ACTIVITY = None
    version = None
    

    @staticmethod
    def isMemoryRestrictive():
        if AndroidUtil.version < 30:
            return True
        return False
    

    @staticmethod
    def isAndroid():
        return True
# from android.app.Activity import Activity
# from android.os.Build import Build


def _AndroidUtil_NULL_ACTIVITY():
    from ab.android.app.Activity import Activity
    return Activity()

lazy_static(AndroidUtil, "NULL_ACTIVITY", _AndroidUtil_NULL_ACTIVITY)

def _AndroidUtil_version():
    from ab.android.os.Build import Build
    return java_parse_int(Build.VERSION.SDK, 10)

lazy_static(AndroidUtil, "version", _AndroidUtil_version)

