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
# package org.allbinary.android.input.api3

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class HideVirtualKeyboardRunnable(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "activity" not in vars(self): self.activity = None
    

    @java_hints(activity="Activity")
    def __init__(self, activity):
        from ab.android.app.Activity import Activity
        HideVirtualKeyboardRunnable._init_fields(self)
        self.activity = activity
    

    def run(self):
        from ab.android.content.Context import Context
        from ab.android.os.IBinder import IBinder
        from ab.android.view.View import View
        from ab.android.view.inputmethod.InputMethodManager import InputMethodManager
        from ab.org.allbinary.android.activity.ViewCompositeInterface import ViewCompositeInterface
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        try:
            inputMethodManager = self.activity.getSystemService(Context.INPUT_METHOD_SERVICE)
            viewCompositeInterface = self.activity
            if viewCompositeInterface is None:
                ForcedLogUtil.log("Activity Null", self)
            view = viewCompositeInterface.getView()
            if view.getWindowToken() is None:
                self.logUtil.putF("Unable to hide virtual keyboard as window token is null - This usually happens during loading when the view is not attached to a window", self, commonStrings.RUN)
                return
            token = view.getWindowToken()
            inputMethodManager.hideSoftInputFromWindow(token, 0)
        except Exception as e:
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
# from android.app.Activity import Activity
# from android.content.Context import Context
# from android.os.IBinder import IBinder
# from android.view.View import View
# from android.view.inputmethod.InputMethodManager import InputMethodManager
# from org.allbinary.android.activity.ViewCompositeInterface import ViewCompositeInterface
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


