# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.android

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.android.view.View import View


class ViewSwapper(object):
    NULL_VIEW_ARRAY = [None] * (0)

    def _init_fields(self):
        if "rootViewId" not in vars(self): self.rootViewId = 0
        if "activity" not in vars(self): self.activity = None
        self.currentMainViewId = -1
        self.mainViewArray = ViewSwapper.NULL_VIEW_ARRAY
        self.topViewArray = ViewSwapper.NULL_VIEW_ARRAY
    

    @java_hints(activity="Activity", rootViewId="int")
    def __init__(self, activity, rootViewId):
        from ab.android.app.Activity import Activity
        ViewSwapper._init_fields(self)
        self.activity = activity
        self.rootViewId = rootViewId
    

    @java_hints(viewArray="list[View]")
    def setMainViews(self, viewArray):
        self.mainViewArray = viewArray
    

    @java_hints(topViewArray="list[View]")
    def setTopViewArray(self, topViewArray):
        self.topViewArray = topViewArray
    

    @java_hints(id="int")
    def setMainView(self, id):
        from ab.android.view.ViewGroup import ViewGroup
        viewGroup = self.activity.findViewById(self.rootViewId)
        if id != self.currentMainViewId:
            for index in range(0, len(self.topViewArray)):
                viewGroup.removeView(self.topViewArray[index])
            for index in range(0, len(self.mainViewArray)):
                if id != self.mainViewArray[index].getId():
                    viewGroup.removeView(self.mainViewArray[index])
            for index in range(0, len(self.mainViewArray)):
                if id == self.mainViewArray[index].getId():
                    viewGroup.addView(self.mainViewArray[index])
                    self.currentMainViewId = id
            for index in range(0, len(self.topViewArray)):
                viewGroup.addView(self.topViewArray[index])
# from android.app.Activity import Activity
# from android.view.ViewGroup import ViewGroup


