#! /bin/csh -f
#*********************************************************************
#                                                     21 December 2012
#               Andrew J. Worth
#               andy@neuromorphometrics.com
#
#               Neuromorphometrics
#               22 Westminster Street
#               Somerville, MA  02144-1630  USA
#
#               http://neuromorphometrics.com
#
#*********************************************************************
#*                                                                   *
#*  (c) Copyright 2012 Neuromorphometrics      All rights reserved   *
#*                                                                   *
#*********************************************************************

# run this file from the main project directory

set NVM = ~/Development/src/NVM-osx/nvm.app/Contents/MacOS/nvm

#setenv MallocScribble yes
#setenv MallocPreScribble yes
#setenv MallocGuardEdges yes
#setenv MallocStackLogging yes
#setenv MallocStackLoggingNoCompact yes
#setenv MallocErrorAbort yes

set HERE = `pwd`
echo HERE is $HERE
set ME = $HERE/$0
echo ME is $ME

set DATE = `date '+%y%m%d%H%M%S'`

set PID    = $1
set SCN    = $2
set SCRIPT = "xml/visualization/$3"

set ARGS = "-noUI -noReRun -v"

echo " "
echo " Sulci3D.run.csh running $SCRIPT"
echo "------------------------------------------------------------"
echo "$NVM $ARGS -loadScript $SCRIPT $PID $SCN"
$NVM $ARGS -loadScript $SCRIPT $PID $SCN

echo ""
echo "------------------------------------------------------------"
echo " All Done with Sulci3D.run.csh"
echo "------------------------------------------------------------"
echo ""
