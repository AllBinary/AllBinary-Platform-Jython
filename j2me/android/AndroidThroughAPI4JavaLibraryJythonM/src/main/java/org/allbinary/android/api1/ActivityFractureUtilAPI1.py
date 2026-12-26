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
# package org.allbinary.android.api1

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.android.ActivityFractureUtil import ActivityFractureUtil


@java_inherited_overloads
class ActivityFractureUtilAPI1(ActivityFractureUtil):
    instance = None

    def __init__(self):
        super(ActivityFractureUtilAPI1, self).__init__()
    

    @staticmethod
    def getInstance():
        return ActivityFractureUtilAPI1.instance
    

    # throws Exception
    @java_hints(activity="Activity")
    def process(self, activity):
        from ab.android.app.Activity import Activity
        pass
    

    @java_hints(activity="Activity")
    def setFullScreen(self, activity):
        from ab.android.app.Activity import Activity
        from ab.android.view.WindowManager import WindowManager
        activity.getWindow().setFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN, WindowManager.LayoutParams.FLAG_FULLSCREEN)
# from android.app.Activity import Activity
# from android.view.WindowManager import WindowManager


def _ActivityFractureUtilAPI1_instance():
    return ActivityFractureUtilAPI1()

lazy_static(ActivityFractureUtilAPI1, "instance", _ActivityFractureUtilAPI1_instance)

