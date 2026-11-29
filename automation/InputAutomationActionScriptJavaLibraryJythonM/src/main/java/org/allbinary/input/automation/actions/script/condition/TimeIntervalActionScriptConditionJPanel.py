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
# package org.allbinary.input.automation.actions.script.condition

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class TimeIntervalActionScriptConditionJPanel(JPanel):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("timeIntervalActionScriptConditionInterface", None)
        vars(self).setdefault("jLabel1", None)
        vars(self).setdefault("jLabel2", None)
        vars(self).setdefault("okJButton", None)
        vars(self).setdefault("timeIntervalActionJButton", None)
        vars(self).setdefault("timeIntervalActionJDialog", None)
        vars(self).setdefault("timeIntervalJTextField", None)
        vars(self).setdefault("titleJLabel", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "timeIntervalActionScriptConditionInterface" not in vars(self): self.timeIntervalActionScriptConditionInterface = None
        if "jLabel1" not in vars(self): self.jLabel1 = None
        if "jLabel2" not in vars(self): self.jLabel2 = None
        if "okJButton" not in vars(self): self.okJButton = None
        if "timeIntervalActionJButton" not in vars(self): self.timeIntervalActionJButton = None
        if "timeIntervalActionJDialog" not in vars(self): self.timeIntervalActionJDialog = None
        if "timeIntervalJTextField" not in vars(self): self.timeIntervalJTextField = None
        if "titleJLabel" not in vars(self): self.titleJLabel = None
    

    def __init__(self, timeIntervalActionScriptConditionInterface):
        TimeIntervalActionScriptConditionJPanel._java_defaults(self)
        super(TimeIntervalActionScriptConditionJPanel, self).__init__()
        TimeIntervalActionScriptConditionJPanel._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.initComponents()
        self.timeIntervalActionScriptConditionInterface = timeIntervalActionScriptConditionInterface
        self.set()
    

    def set(self):
        self.getTimeIntervalJTextField().setText(unicode(self.timeIntervalActionScriptConditionInterface.getTimeDelayHelper().delay))
        self.timeIntervalActionScriptConditionInterface.log()
    

    def update(self):
        self.timeIntervalActionScriptConditionInterface.getTimeDelayHelper().delay = unicode(self.getTimeIntervalJTextField().getText())
        self.timeIntervalActionScriptConditionInterface.log()
    

    def getTimeIntervalJTextField(self):
        return self.timeIntervalJTextField
    

    def setTimeIntervalJTextField(self, timeIntervalJTextField):
        self.timeIntervalJTextField = timeIntervalJTextField
    

    def getTimeIntervalActionJDialog(self):
        return self.timeIntervalActionJDialog
    

    def setTimeIntervalActionJDialog(self, timeIntervalActionJDialog):
        self.timeIntervalActionJDialog = timeIntervalActionJDialog
    

    def initComponents(self):
        self.timeIntervalActionJDialog = JDialog()
        self.titleJLabel = JLabel()
        self.okJButton = JButton()
        self.jLabel2 = JLabel()
        self.timeIntervalJTextField = JTextField()
        self.timeIntervalActionJButton = JButton()
        self.jLabel1 = JLabel()
        self.timeIntervalActionJDialog.setMinimumSize(Dimension(250, 150))
        self.titleJLabel.setText("Time Interval Condition Options")
        self.okJButton.setText("OK")
        _java_listener_owner = self
        class _JavaListenerN67026(ActionListener):
            
            

            def actionPerformed(self, evt):
                (self if hasattr(self, "okJButtonActionPerformed") else _java_listener_owner).okJButtonActionPerformed(evt)
        self.okJButton.addActionListener(_JavaListenerN67026()
            )
        self.jLabel2.setText("Time (ms):")
        timeIntervalActionJDialogLayout = GroupLayout(self.timeIntervalActionJDialog.getContentPane())
        self.timeIntervalActionJDialog.getContentPane().setLayout(timeIntervalActionJDialogLayout)
        timeIntervalActionJDialogLayout.setHorizontalGroup(timeIntervalActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(timeIntervalActionJDialogLayout.createSequentialGroup().addGroup(timeIntervalActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.TRAILING).addGroup(GroupLayout.Alignment.LEADING, timeIntervalActionJDialogLayout.createSequentialGroup().addGap(82, 82, 82).addComponent(self.okJButton)).addGroup(GroupLayout.Alignment.LEADING, timeIntervalActionJDialogLayout.createSequentialGroup().addGap(32, 32, 32).addGroup(timeIntervalActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(timeIntervalActionJDialogLayout.createSequentialGroup().addComponent(self.jLabel2).addGap(16, 16, 16).addComponent(self.timeIntervalJTextField, GroupLayout.DEFAULT_SIZE, 85, Short.MAX_VALUE)).addComponent(self.titleJLabel)))).addContainerGap(36, Short.MAX_VALUE)))
        timeIntervalActionJDialogLayout.setVerticalGroup(timeIntervalActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(timeIntervalActionJDialogLayout.createSequentialGroup().addContainerGap().addComponent(self.titleJLabel).addGap(20, 20, 20).addGroup(timeIntervalActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel2).addComponent(self.timeIntervalJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addGap(15, 15, 15).addComponent(self.okJButton).addContainerGap()))
        self.setMinimumSize(Dimension(100, 0))
        self.timeIntervalActionJButton.setText("Edit")
        _java_listener_owner = self
        class _JavaListenerN68211(ActionListener):
            
            

            def actionPerformed(self, evt):
                (self if hasattr(self, "timeIntervalActionJButtonActionPerformed") else _java_listener_owner).timeIntervalActionJButtonActionPerformed(evt)
        self.timeIntervalActionJButton.addActionListener(_JavaListenerN68211()
            )
        self.jLabel1.setText("Time Interval:")
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jLabel1).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, GroupLayout.DEFAULT_SIZE, Short.MAX_VALUE).addComponent(self.timeIntervalActionJButton)))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel1).addComponent(self.timeIntervalActionJButton)))
    

    def okJButtonActionPerformed(self, evt):
        self.update()
        self.getTimeIntervalActionJDialog().setVisible(False)
    

    def timeIntervalActionJButtonActionPerformed(self, evt):
        self.getTimeIntervalActionJDialog().setVisible(True)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.Dimension import Dimension
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton
# from javax.swing.JDialog import JDialog
# from javax.swing.JLabel import JLabel
# from javax.swing.JTextField import JTextField
# from javax.swing.LayoutStyle import LayoutStyle


