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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.thread.ARunnable import ARunnable


@java_inherited_overloads
class ProgressRunnable(ARunnable):
    def _java_defaults(self):
        vars(self).setdefault("midletActivity", None)
        vars(self).setdefault("progressCanvas", None)

    def _init_fields(self):
        if "midletActivity" not in vars(self): self.midletActivity = None
        if "progressCanvas" not in vars(self): self.progressCanvas = None
    

    def __init__(self, midletActivity, progressCanvas):
        ProgressRunnable._java_defaults(self)
        from ab.android.app.Activity import Activity
        from ab.org.allbinary.android.activity.MidletActivityBase import MidletActivityBase
        from ab.org.allbinary.android.activity.SimpleProgressActivityInterface import SimpleProgressActivityInterface
        super(ProgressRunnable, self).__init__()
        ProgressRunnable._init_fields(self)
        midletActivity2 = midletActivity
        self.midletActivity = midletActivity2
        self.progressCanvas = progressCanvas
    

    def run(self):
        pass
# from android.app.Activity import Activity
# from org.allbinary.android.activity.MidletActivityBase import MidletActivityBase
# from org.allbinary.android.activity.SimpleProgressActivityInterface import SimpleProgressActivityInterface


