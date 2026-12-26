# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.android

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullAndroidCanvas(object):
    NULL_CANVAS = None
    NULL_MEDIA_PLAYER = None
# from android.graphics.Canvas import Canvas
# from android.media.MediaPlayer import MediaPlayer


def _NullAndroidCanvas_NULL_CANVAS():
    from ab.android.graphics.Canvas import Canvas
    return Canvas()

lazy_static(NullAndroidCanvas, "NULL_CANVAS", _NullAndroidCanvas_NULL_CANVAS)

def _NullAndroidCanvas_NULL_MEDIA_PLAYER():
    from ab.android.media.MediaPlayer import MediaPlayer
    return MediaPlayer()

lazy_static(NullAndroidCanvas, "NULL_MEDIA_PLAYER", _NullAndroidCanvas_NULL_MEDIA_PLAYER)

