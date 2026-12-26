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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.canvas.transition.progress.ProgressRunnable import ProgressRunnable


@java_inherited_overloads
class DismissTitleProgressBarRunnable(ProgressRunnable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("ZOOM_OUT_AND_IN", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.transition.TransistionTypes import TransistionTypes
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.ZOOM_OUT_AND_IN = [TransistionTypes.getInstance().ZOOM_OUT, TransistionTypes.getInstance().ZOOM_IN]
    

    @java_hints(midletActivity="Activity", progressCanvas="ProgressCanvas")
    def __init__(self, midletActivity, progressCanvas):
        DismissTitleProgressBarRunnable._java_defaults(self)
        from ab.android.app.Activity import Activity
        super(DismissTitleProgressBarRunnable, self).__init__(midletActivity, progressCanvas)
        DismissTitleProgressBarRunnable._init_fields(self)
    

    def run(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.midletActivity.onDismissProgress(self.ZOOM_OUT_AND_IN)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
# from org.allbinary.animation.transition.TransistionTypes import TransistionTypes
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from android.app.Activity import Activity


