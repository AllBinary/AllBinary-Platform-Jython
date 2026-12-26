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
# package org.allbinary.android.api19

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.api5.ActivityFractureUtilAPI5 import ActivityFractureUtilAPI5


@java_inherited_overloads
class ActivityFractureUtilAPI19(ActivityFractureUtilAPI5):
    instance19 = None

    def __init__(self):
        super(ActivityFractureUtilAPI19, self).__init__()
    

    @staticmethod
    def getInstance():
        return ActivityFractureUtilAPI19.instance19
    

    @java_hints(activity="Activity")
    def setFullScreen(self, activity):
        from ab.android.app.Activity import Activity
        from ab.android.view.View import View
        decorView = activity.getWindow().getDecorView()
        visibility = View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_FULLSCREEN
        decorView.setSystemUiVisibility(visibility)
# from android.app.Activity import Activity
# from android.view.View import View


def _ActivityFractureUtilAPI19_instance19():
    return ActivityFractureUtilAPI19()

lazy_static(ActivityFractureUtilAPI19, "instance19", _ActivityFractureUtilAPI19_instance19)

