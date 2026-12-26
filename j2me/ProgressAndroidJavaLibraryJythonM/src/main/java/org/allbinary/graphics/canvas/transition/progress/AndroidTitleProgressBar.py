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
# package org.allbinary.graphics.canvas.transition.progress

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas


@java_inherited_overloads
class AndroidTitleProgressBar(ProgressCanvas):
    class TitleProgressBarSetProgressRunnable(object):

        def _init_fields(self):
            if "androidTitleProgressBar" not in vars(self): self.androidTitleProgressBar = None
        

        @java_hints(androidTitleProgressBar="AndroidTitleProgressBar")
        def __init__(self, androidTitleProgressBar):
            AndroidTitleProgressBar.TitleProgressBarSetProgressRunnable._init_fields(self)
            self.androidTitleProgressBar = androidTitleProgressBar
        

        def run(self):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            try:
                value = int(self.androidTitleProgressBar.getValue())
                self.androidTitleProgressBar.progressActivity.onTitleProgressBarSetProgress(value)
            except Exception as e:
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    class TitleProgressBarPortionSetProgressRunnable(object):

        def _init_fields(self):
            if "androidTitleProgressBar" not in vars(self): self.androidTitleProgressBar = None
        

        @java_hints(androidTitleProgressBar="AndroidTitleProgressBar")
        def __init__(self, androidTitleProgressBar):
            AndroidTitleProgressBar.TitleProgressBarPortionSetProgressRunnable._init_fields(self)
            self.androidTitleProgressBar = androidTitleProgressBar
        

        def run(self):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            try:
                value = int((self.androidTitleProgressBar.getValue() + java_divide(self.androidTitleProgressBar.getMaxValue(), self.androidTitleProgressBar.portion)))
                self.androidTitleProgressBar.progressActivity.onTitleProgressBarSetProgress(value)
            except Exception as e:
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    class ShowTitleProgressBarRunnable(object):

        def _init_fields(self):
            if "androidTitleProgressBar" not in vars(self): self.androidTitleProgressBar = None
        

        @java_hints(androidTitleProgressBar="AndroidTitleProgressBar")
        def __init__(self, androidTitleProgressBar):
            AndroidTitleProgressBar.ShowTitleProgressBarRunnable._init_fields(self)
            self.androidTitleProgressBar = androidTitleProgressBar
        

        def run(self):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            try:
                maxValue = int(self.androidTitleProgressBar.getMaxValue())
                self.androidTitleProgressBar.progressActivity.onShowTitleProgressBar(maxValue, False)
            except Exception as e:
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    class DismissTitleProgressBarRunnable(object):

        def _init_fields(self):
            if "androidTitleProgressBar" not in vars(self): self.androidTitleProgressBar = None
        

        @java_hints(androidTitleProgressBar="AndroidTitleProgressBar")
        def __init__(self, androidTitleProgressBar):
            AndroidTitleProgressBar.DismissTitleProgressBarRunnable._init_fields(self)
            self.androidTitleProgressBar = androidTitleProgressBar
        

        def run(self):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            try:
                self.androidTitleProgressBar.progressActivity.onDismissTitleProgressBar()
            except Exception as e:
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    def _java_defaults(self):
        vars(self).setdefault("showTitleProgressBarRunnable", None)
        vars(self).setdefault("dismissTitleProgressBarRunnable", None)
        vars(self).setdefault("progressDialogPortionSetProgressRunnable", None)
        vars(self).setdefault("progressDialogSetProgressRunnable", None)
        vars(self).setdefault("progressActivity", None)
        vars(self).setdefault("portion", 0)

    def _init_fields(self):
        from ab.org.allbinary.android.activity.NullProgressActivity import NullProgressActivity
        self.showTitleProgressBarRunnable = java_new_inner(self, AndroidTitleProgressBar.ShowTitleProgressBarRunnable, self)
        self.dismissTitleProgressBarRunnable = java_new_inner(self, AndroidTitleProgressBar.DismissTitleProgressBarRunnable, self)
        self.progressDialogPortionSetProgressRunnable = java_new_inner(self, AndroidTitleProgressBar.TitleProgressBarPortionSetProgressRunnable, self)
        self.progressDialogSetProgressRunnable = java_new_inner(self, AndroidTitleProgressBar.TitleProgressBarSetProgressRunnable, self)
        self.progressActivity = NullProgressActivity.NULL_PROGRESS_ACTIVITY
        self.portion = 0
    

    @java_hints(title="str", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, backgroundBasicColor, foregroundBasicColor):
        AndroidTitleProgressBar._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(AndroidTitleProgressBar, self).__init__(title, backgroundBasicColor, foregroundBasicColor)
        AndroidTitleProgressBar._init_fields(self)
    

    @java_hints(activity="ProgressActivityInterface")
    def init(self, activity):
        from ab.org.allbinary.android.activity.ProgressActivityInterface import ProgressActivityInterface
        self.progressActivity = activity
    

    def isInitialized(self):
        from ab.org.allbinary.android.activity.NullProgressActivity import NullProgressActivity
        if self.progressActivity is not NullProgressActivity.NULL_PROGRESS_ACTIVITY:
            return True
        else:
            return False
    

    def start(self):
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.START_METHOD_NAME)
            java_super_call(super(AndroidTitleProgressBar, self), "start")
            self.progressActivity.runOnUiThread(self.showTitleProgressBarRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.START_METHOD_NAME, e)
    

    def end(self):
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.END_METHOD_NAME)
            self.progressActivity.runOnUiThread(self.dismissTitleProgressBarRunnable)
            java_super_call(super(AndroidTitleProgressBar, self), "end")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.END_METHOD_NAME, e)
    

    @java_hints(value="int", text="str", index="int")
    def addPortion(self, value, text, index):
        try:
            java_super_call(super(AndroidTitleProgressBar, self), "addPortion", value, text, index)
            self.portion = value
            self.progressActivity.runOnUiThread(self.progressDialogPortionSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.ADD_PORTION, e)
    

    @java_hints(value="int", text="str")
    def addNormalPortion(self, value, text):
        try:
            java_super_call(super(AndroidTitleProgressBar, self), "addNormalPortion", value, text)
            self.portion = value
            self.progressActivity.runOnUiThread(self.progressDialogPortionSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.ADD_PORTION, e)
    

    @java_hints(value="int")
    def setValue(self, value):
        try:
            java_super_call(super(AndroidTitleProgressBar, self), "setValue", value)
            self.progressActivity.runOnUiThread(self.progressDialogSetProgressRunnable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "setValue", e)
    

    def waitUntilDisplayed(self):
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.android.activity.NullProgressActivity import NullProgressActivity
# from org.allbinary.android.activity.ProgressActivityInterface import ProgressActivityInterface
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


